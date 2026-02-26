// marksheet.js
// Handles the subject marksheet: grade calculation, GPA, and adding new rows.

let rowCount = 5;

function gradeLetter(n) {
  if (!n || isNaN(n)) return '—';
  if (n >= 85) return 'A';
  if (n >= 70) return 'B';
  if (n >= 55) return 'C';
  return 'D';
}

function gradeClass(letter) {
  const map = { A: 'gA', B: 'gB', C: 'gC', D: 'gD', '—': 'gB' };
  return map[letter] || 'gB';
}

function calcGrades() {
  const rows  = document.querySelectorAll('#msBody tr');
  let total   = 0;
  let count   = 0;

  rows.forEach(row => {
    const inputs = row.querySelectorAll('.m-input');
    const n      = parseInt(inputs[1].value, 10);
    const letter = gradeLetter(n);
    const pill   = row.querySelector('.g-pill');

    if (pill) {
      pill.textContent = letter;
      pill.className   = 'g-pill ' + gradeClass(letter);
    }

    if (!isNaN(n)) {
      total += n;
      count++;
    }
  });

  const gpa = count
    ? Math.min(4.0, (total / count) / 25).toFixed(1)
    : '—';

  document.getElementById('gpaVal').textContent = gpa;
}

function addRow() {
  const tbody = document.getElementById('msBody');
  const tr    = document.createElement('tr');

  tr.innerHTML = `
    <td>
      <input
        style="border:none;background:transparent;font-family:'Instrument Sans',sans-serif;
               font-size:0.86rem;color:var(--ink);width:140px;outline:none;"
        placeholder="Subject name"
        type="text"
      />
    </td>
    <td><input class="m-input" type="number" min="0" max="40"  placeholder="—" oninput="calcGrades()"/></td>
    <td><input class="m-input" type="number" min="0" max="100" placeholder="—" oninput="calcGrades()"/></td>
    <td><span class="g-pill gB">—</span></td>
  `;

  tbody.appendChild(tr);
  rowCount++;
}
