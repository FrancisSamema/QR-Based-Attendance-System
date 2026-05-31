import csv
from datetime import datetime
from openpyxl import Workbook

today = datetime.now().strftime("%d-%m-%Y")

rows = ""

# ---------- LOAD DATA ----------
try:
    with open("attendance.csv") as f:
        reader = csv.DictReader(f)

        for row in reader:
            rows += f"""
            <tr>
            <td>{row['Name']}</td>
            <td>{row['Reg No']}</td>
            <td>{row['Date']}</td>
            <td>{row['Time']}</td>
            <td>{row['Status']}</td>
            </tr>
            """
except:
    pass

# ---------- HTML ----------
html = f"""
<html>
<head>

<meta http-equiv="Cache-Control" content="no-cache">
<title>Smart Attendance Dashboard</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

<style>
body {{
    font-family:Segoe UI;
    background:#f4f7fb;
    text-align:center;
    transition:0.3s;
}}

.dark {{
    background:#121212;
    color:white;
}}

.card {{
    display:inline-block;
    padding:15px;
    margin:10px;
    border-radius:10px;
    background:white;
}}

.dark .card {{
    background:#1e1e1e;
}}

button {{
    padding:10px 20px;
    margin:10px;
    border:none;
    border-radius:8px;
    background:#2FA36B;
    color:white;
    cursor:pointer;
}}

input {{
    padding:10px;
    border-radius:8px;
    border:1px solid #ccc;
}}

.dark input {{
    background:#222;
    color:white;
    border:1px solid #555;
}}

table {{
    margin:auto;
    width:90%;
    border-collapse:collapse;
    background:white;
}}

.dark table {{
    background:#1e1e1e;
    color:white;
}}

th,td {{
    padding:10px;
    border:1px solid #ddd;
}}

.dark td {{
    border:1px solid #555;
}}

th {{
    background:#4CAF50;
    color:white;
}}
</style>

</head>

<body>

<h1>📊 Smart Attendance Dashboard</h1>
<h3>{today}</h3>

<button onclick="toggleMode()">🌙 Mode</button>
<button onclick="location.reload()">🔄 Refresh</button>
<button onclick="downloadExcel()">⬇ Download Excel</button>

<br>

<input type="date" id="dateFilter" onchange="filterByDate()">
<input type="text" id="searchInput" placeholder="Search..." onkeyup="searchStudent()">

<br>

<div>
<div class="card">Present<br><span id="present">0</span></div>
<div class="card">Half Day<br><span id="half">0</span></div>
<div class="card">Late<br><span id="late">0</span></div>
<div class="card">Absent<br><span id="absent">0</span></div>
<div class="card">%<br><span id="percent">0</span></div>
</div>

<br>

<button onclick="toggleTodayChart(this)">📊 Today Chart</button>
<button onclick="toggleMonthlyChart(this)">📅 Monthly Chart</button>

<div id="chartBox" style="display:none;width:300px;margin:auto;">
<canvas id="chart"></canvas>
</div>

<table>
<tr>
<th>Name</th><th>Reg No</th><th>Date</th><th>Time</th><th>Status</th>
</tr>
{rows}
</table>

<script>

let chart = null;

function getToday(){{
    let t = new Date();
    let d = String(t.getDate()).padStart(2,'0');
    let m = String(t.getMonth()+1).padStart(2,'0');
    let y = t.getFullYear();
    return d+"-"+m+"-"+y;
}}

function applyFilter(date){{

    let p=0,h=0,l=0,a=0;

    document.querySelectorAll("table tr").forEach((row,i)=>{{
        if(i===0) return;

        let rowDate = row.cells[2].innerText.trim();
        let status  = row.cells[4].innerText.trim();

        if(rowDate === date){{
            row.style.display="";

            if(status === "Present") p++;
            else if(status === "Half Day") h++;
            else if(status === "Late") l++;
            else if(status === "Absent") a++;
        }}
        else{{
            row.style.display="none";
        }}
    }});

    document.getElementById("present").innerText = p;
    document.getElementById("half").innerText    = h;
    document.getElementById("late").innerText    = l;
    document.getElementById("absent").innerText  = a;

    let total = p+h+l+a;

    let percent = total > 0 
        ? ((p + h*0.5 + l*0.75) / total * 100).toFixed(1) 
        : 0;

    document.getElementById("percent").innerText = percent;

    return [p,h,l,a];
}}

window.onload = function(){{
    applyFilter(getToday());
}}

function filterByDate(){{
    let val = document.getElementById("dateFilter").value;

    if(!val){{
        applyFilter(getToday());
        return;
    }}

    let [y,m,d] = val.split("-");
    applyFilter(d+"-"+m+"-"+y);
}}

function searchStudent(){{
    let input = document.getElementById("searchInput").value.toLowerCase();

    document.querySelectorAll("table tr").forEach((row,i)=>{{
        if(i===0) return;

        let name = row.cells[0].innerText.toLowerCase();
        let reg  = row.cells[1].innerText.toLowerCase();

        if(name.includes(input) || reg.includes(input)){{
            row.style.display="";
        }} else {{
            row.style.display="none";
        }}
    }});
}}

function toggleMode(){{
    document.body.classList.toggle("dark");

    // 🔥 BUG FIX
    document.body.style.display="none";
    document.body.offsetHeight;
    document.body.style.display="";
}}

function toggleTodayChart(btn){{
    let box = document.getElementById("chartBox");

    if(box.style.display==="none"){{
        box.style.display="block";
        btn.innerText="❌ Hide Today";

        if(chart) chart.destroy();

        let val = document.getElementById("dateFilter").value;
        let date = val ? val.split("-").reverse().join("-") : getToday();

        let data = applyFilter(date);

        chart = new Chart(document.getElementById("chart"), {{
            type:'pie',
            data:{{
                labels:['Present','Half Day','Late','Absent'],
                datasets:[{{data:data}}]
            }}
        }});

    }} else {{
        box.style.display="none";
        btn.innerText="📊 Today Chart";
        if(chart) chart.destroy();
    }}
}}

function toggleMonthlyChart(btn){{
    let box = document.getElementById("chartBox");

    if(box.style.display==="none"){{
        box.style.display="block";
        btn.innerText="❌ Hide Monthly";

        if(chart) chart.destroy();

        let monthData = {{}};

        document.querySelectorAll("table tr").forEach((row,i)=>{{
            if(i===0) return;

            let date = row.cells[2].innerText;
            let status = row.cells[4].innerText;

            let m = date.split("-")[1];

            if(!monthData[m]) monthData[m]=0;

            if(status==="Present") monthData[m]++;
        }});

        chart = new Chart(document.getElementById("chart"), {{
            type:'bar',
            data:{{
                labels:Object.keys(monthData),
                datasets:[{{label:"Monthly Present",data:Object.values(monthData)}}]
            }}
        }});

    }} else {{
        box.style.display="none";
        btn.innerText="📅 Monthly Chart";
        if(chart) chart.destroy();
    }}
}}

function downloadExcel(){{
    window.location.href="attendance.xlsx";
}}

</script>

</body>
</html>
"""

with open("attendance_dashboard.html","w",encoding="utf-8") as f:
    f.write(html)

# ---------- EXCEL ----------
wb = Workbook()
ws = wb.active
ws.append(["Name","Reg No","Date","Time","Status"])

try:
    with open("attendance.csv") as f:
        reader = csv.DictReader(f)
        for r in reader:
            ws.append([r["Name"],r["Reg No"],r["Date"],r["Time"],r["Status"]])
except:
    pass

wb.save("attendance.xlsx")

print("✅ PERFECT SYSTEM READY")