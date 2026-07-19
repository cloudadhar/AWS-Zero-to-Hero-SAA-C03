const rubricMaximums = {
  documentation: 25,
  architecture: 20,
  validationEvidence: 20,
  securitySanitization: 15,
  cleanup: 10,
  reflection: 10,
};

const scoreSubmission = (submission) => Object.entries(rubricMaximums)
  .reduce((total, [key]) => total + Number(submission.scores?.[key] || 0), 0);

const summarizeLearner = (learner) => {
  const submissions = Array.isArray(learner.submissions) ? learner.submissions : [];
  const totals = submissions.map(scoreSubmission);
  return {
    ...learner,
    submissions,
    completed: totals.length,
    average: totals.length ? totals.reduce((sum, score) => sum + score, 0) / totals.length : 0,
    best: totals.length ? Math.max(...totals) : 0,
  };
};

const escapeHtml = (value) => String(value)
  .replaceAll("&", "&amp;")
  .replaceAll("<", "&lt;")
  .replaceAll(">", "&gt;")
  .replaceAll('"', "&quot;")
  .replaceAll("'", "&#039;");

const sortLearners = (learners) => learners.sort((a, b) =>
  b.average - a.average || b.completed - a.completed || b.best - a.best || a.github.localeCompare(b.github));

const renderTopFive = (learners) => {
  const grid = document.querySelector("#topFiveGrid");
  const empty = document.querySelector("#emptyTopFive");
  const topFive = learners.slice(0, 5);
  grid.innerHTML = topFive.map((learner) => `<article class="top-five-card">
    <div class="rank">#${learner.rank}</div>
    <h3>${escapeHtml(learner.displayName || learner.github)}</h3>
    <p class="meta">@${escapeHtml(learner.github)}</p>
    <div class="score">${learner.average.toFixed(1)}</div>
    <p class="meta">${learner.completed} reviewed challenge${learner.completed === 1 ? "" : "s"}</p>
  </article>`).join("");
  empty.hidden = topFive.length !== 0;
};

const renderLearners = (learners, query = "") => {
  const body = document.querySelector("#leaderboardBody");
  const empty = document.querySelector("#emptyLearners");
  const filtered = learners.filter((learner) =>
    `${learner.displayName || ""} ${learner.github}`.toLowerCase().includes(query.toLowerCase()));

  body.innerHTML = filtered.map((learner) => {
    const latestEvidence = learner.submissions.at(-1)?.evidenceUrl;
    const name = learner.displayName || learner.github;
    return `<tr>
      <td><strong>#${learner.rank}</strong></td>
      <td><div class="learner"><span class="avatar">${escapeHtml(name.charAt(0).toUpperCase())}</span><div>${escapeHtml(name)}<br><small>@${escapeHtml(learner.github)}</small></div></div></td>
      <td>${learner.completed}</td>
      <td>${learner.average.toFixed(1)}</td>
      <td>${learner.best}</td>
      <td>${latestEvidence ? `<a class="evidence-link" href="${escapeHtml(latestEvidence)}">Review</a>` : "-"}</td>
    </tr>`;
  }).join("");
  empty.hidden = filtered.length !== 0;
  document.querySelector(".table-wrap").hidden = filtered.length === 0;
};

const renderContributors = (contributors) => {
  const grid = document.querySelector("#contributorGrid");
  const empty = document.querySelector("#emptyContributors");
  grid.innerHTML = contributors
    .sort((a, b) => Number(b.contributions) - Number(a.contributions) || a.github.localeCompare(b.github))
    .map((contributor) => `<article class="contributor-card">
      <h3>@${escapeHtml(contributor.github)}</h3>
      <p><strong>${Number(contributor.contributions) || 0}</strong> recognized contributions</p>
      <div>${(contributor.areas || []).map((area) => `<span class="tag">${escapeHtml(area)}</span>`).join("")}</div>
    </article>`).join("");
  empty.hidden = contributors.length !== 0;
};

const initialize = async () => {
  try {
    const response = await fetch("data.json", { cache: "no-store" });
    if (!response.ok) throw new Error("Leaderboard data could not be loaded.");
    const data = await response.json();
    const learners = sortLearners((data.learners || []).map(summarizeLearner))
      .map((learner, index) => ({ ...learner, rank: index + 1 }));
    const submissionCount = learners.reduce((sum, learner) => sum + learner.completed, 0);
    const overallAverage = submissionCount
      ? learners.reduce((sum, learner) => sum + learner.average * learner.completed, 0) / submissionCount
      : null;

    document.querySelector("#learnerCount").textContent = learners.length;
    document.querySelector("#submissionCount").textContent = submissionCount;
    document.querySelector("#averageScore").textContent = overallAverage === null ? "-" : overallAverage.toFixed(1);
    document.querySelector("#topScore").textContent = learners.length ? learners[0].average.toFixed(1) : "-";
    renderTopFive(learners);
    renderLearners(learners);
    renderContributors(data.contributors || []);
    document.querySelector("#learnerSearch").addEventListener("input", (event) => renderLearners(learners, event.target.value));
  } catch (error) {
    document.querySelector("#emptyLearners").hidden = false;
    document.querySelector("#emptyLearners").innerHTML = `<strong>Dashboard data unavailable.</strong><p>${escapeHtml(error.message)}</p>`;
    document.querySelector(".table-wrap").hidden = true;
    document.querySelector("#emptyContributors").hidden = false;
    document.querySelector("#emptyTopFive").hidden = false;
  }
};

initialize();
