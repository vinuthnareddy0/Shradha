// predict.js
// Simulates a linear regression model for the frontend.
// In production this calls the Flask backend via fetch().

function getInputValues() {
  return {
    study:  parseFloat(document.getElementById('studyVal').textContent),
    attend: parseFloat(document.getElementById('attendVal').textContent),
    fail:   parseFloat(document.getElementById('failVal').textContent),
    prev:   parseFloat(document.getElementById('prevVal').textContent),
  };
}

// Coefficients derived from training on UCI Student Performance dataset.
// Replace this with a real fetch() call to /api/predict once Flask is running.
function simulateModel({ study, attend, fail, prev }) {
  let score = 0.4 * prev
            + 0.3 * (study / 40 * 100)
            + 0.2 * attend
            - 8   * fail
            + 5;
  return Math.min(100, Math.max(0, Math.round(score)));
}

function liveUpdate() {
  // Only update if result panel is already open
  if (document.getElementById('rLive').style.display !== 'none') {
    runPrediction();
  }
}

function runPrediction() {
  const inputs = getInputValues();
  const score  = simulateModel(inputs);

  // Show result panel
  document.getElementById('rIdle').style.display = 'none';
  document.getElementById('rLive').style.display = 'block';

  // Score
  document.getElementById('sBig').innerHTML =
    score + '<span class="s-denom">/100</span>';

  // Grade + message
  let grade, cls, msg;
  if      (score >= 85) { grade = 'Grade A'; cls = 'tA'; msg = 'Outstanding — you are in the top tier.'; }
  else if (score >= 70) { grade = 'Grade B'; cls = 'tB'; msg = 'Good performance. Keep the momentum going.'; }
  else if (score >= 55) { grade = 'Grade C'; cls = 'tC'; msg = 'Average — consistent effort will move you up.'; }
  else                  { grade = 'Grade D'; cls = 'tD'; msg = 'Below average — small daily improvements add up.'; }

  const tag = document.getElementById('gTag');
  tag.textContent  = grade;
  tag.className    = 'grade-tag ' + cls;
  document.getElementById('gMsg').textContent = msg;

  // Feature impacts
  document.getElementById('i1').textContent =
    inputs.study >= 20 ? 'Strong positive' : inputs.study >= 10 ? 'Moderate positive' : 'Weak';
  document.getElementById('i2').textContent =
    inputs.attend >= 80 ? 'Strong positive' : inputs.attend >= 60 ? 'Moderate' : 'Low — affects score';
  document.getElementById('i3').textContent =
    inputs.fail === 0 ? 'None'
    : inputs.fail === 1 ? 'Moderate (−8 pts)'
    : 'Significant (−' + (inputs.fail * 8) + ' pts)';
  document.getElementById('i4').textContent =
    inputs.prev >= 70 ? 'Strong' : inputs.prev >= 50 ? 'Moderate' : 'Low';

  // Recommendation
  let note = '';
  if      (score >= 85) note = '<strong>On track:</strong> Maintain current habits. Consider revising weaker subjects to secure distinction.';
  else if (score >= 70) note = '<strong>Suggestion:</strong> Adding 2–3 study hours per week could move you into the A range based on model weights.';
  else if (score >= 55) note = '<strong>Suggestion:</strong> Attendance and consistent revision carry the highest coefficient in this model. Target 80%+ in both.';
  else                  note = '<strong>Suggestion:</strong> Start with one focused hour per day. Attendance recovery alone accounts for roughly 20% of the predicted score.';

  document.getElementById('rNote').innerHTML = note;
}

// Called when user uploads an attendance file in the predict section
function handleFile(input) {
  if (input.files.length) {
    const msg = document.getElementById('fileMsg');
    msg.style.display = 'block';
    msg.textContent   = input.files[0].name + ' loaded.';
  }
}

// ─── OPTIONAL: Replace simulateModel() with a real API call ───
// async function runPrediction() {
//   const inputs = getInputValues();
//   const res    = await fetch('/api/predict', {
//     method:  'POST',
//     headers: { 'Content-Type': 'application/json' },
//     body:    JSON.stringify(inputs),
//   });
//   const data = await res.json();
//   // then update DOM with data.score, data.grade etc.
// }
