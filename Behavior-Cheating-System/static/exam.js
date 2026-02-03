console.log("exam.js loaded");

let focusLoss = 0;
let copyPasteCount = 0;
let answerChanges = {};
let typingCount = {};

document.addEventListener("visibilitychange", () => {
  if (document.hidden) {
    focusLoss++;
    console.log("Focus lost:", focusLoss);
  }
});

// Track copy-paste in all textareas
document.addEventListener("paste", (e) => {
  copyPasteCount++;
  console.log("Copy-Paste detected:", copyPasteCount);
});

// Track typing & answer changes
document.querySelectorAll(".question").forEach((q) => {
  const qid = q.dataset.qid;

  answerChanges[qid] = 0;
  typingCount[qid] = 0;

  const textarea = q.querySelector("textarea");
  const radios = q.querySelectorAll("input[type=radio]");

  if (textarea) {
    textarea.addEventListener("input", () => {
      typingCount[qid]++;
    });
  }

  radios.forEach(radio => {
    radio.addEventListener("change", () => {
      answerChanges[qid]++;
    });
  });
});

function submitExam() {
  let payload = {};

  document.querySelectorAll(".question").forEach((q) => {
    const qid = q.dataset.qid;

    payload[qid] = {
      focus: focusLoss,
      copy_paste: copyPasteCount,
      answer_changes: answerChanges[qid],
      typing: typingCount[qid]
    };
  });

  console.log("Submitting:", payload);

  fetch("/submit", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(payload)
  })
    .then(res => res.json())
    .then(data => {
      document.getElementById("result").innerHTML =
        `Trust Score: ${data.trust_score} | ${data.status}`;
    })
    .catch(err => console.error(err));
}
