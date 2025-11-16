async function loadPredictions(){
    const res = await fetch("https://yourdomain.com/predict"); // replace with your Flask URL
    const data = await res.json();
    const r = data.results;
    let html="";

    html+=`<div class='box'><h2>First to Score</h2>
        <p>${data.teams.A}: ${r.first_A}%</p>
        <p>${data.teams.B}: ${r.first_B}%</p></div>`;

    html+=`<div class='box'><h2>Halftime Win</h2>
        <p>${data.teams.A}: ${r.ht_A}%</p>
        <p>${data.teams.B}: ${r.ht_B}%</p></div>`;

    html+=`<div class='box'><h2>Fulltime Win</h2>
        <p>${data.teams.A}: ${r.ft_A}%</p>
        <p>${data.teams.B}: ${r.ft_B}%</p></div>`;

    html+=`<div class='box'><h2>HT/FT</h2>`;
    for (let key in r.htft={}){ html+=`<p>${key}: ${r["HTFT_"+key]}%</p>`;}
    html+="</div>";

    html+=`<div class='box'><h2>Winning Margins</h2><h3>${data.teams.A}</h3>`;
    for(let key in r.winning_margins[data.teams.A]) html+=`<p>${key}: ${r.winning_margins[data.teams.A][key]}%</p>`;
    html+=`<h3>${data.teams.B}</h3>`;
    for(let key in r.winning_margins[data.teams.B]) html+=`<p>${key}: ${r.winning_margins[data.teams.B][key]}%</p>`;
    html+="</div>";

    html+=`<div class='box'><h2>Any team to win 31+</h2><p>${r.any_31_plus}%</p></div>`;

    html+=`<div class='box'><h2>Quarter Winners % (A)</h2>`;
    r.quarters.forEach((q,i)=>html+=`<p>Q${i+1}: ${q}%</p>`);
    html+="</div>";

    html+=`<div class='box'><h2>Race to Points</h2>
        <p>20 points: A ${r.race_to_20_A}%, B ${r.race_to_20_B}%</p>
        <p>30 points: A ${r.race_to_30_A}%, B ${r.race_to_30_B}%</p>
        <p>50 points: A ${r.race_to_50_A}%, B ${r.race_to_50_B}%</p>
        </div>`;

    document.getElementById("output").innerHTML=html;
}

window.onload=loadPredictions;