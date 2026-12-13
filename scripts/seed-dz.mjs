import fs from "node:fs"

const files = [
  ...fs.readdirSync("DZ-VL1-BANK/json")
    .filter(f => f.endsWith(".json"))
    .map(f => "DZ-VL1-BANK/json/" + f),
  "korg-bass-dz.json"
]

const q = s => "'" + String(s).replace(/'/g, "''") + "'"

const rows = files.map(file => {
  const p = JSON.parse(fs.readFileSync(file, "utf8"))
  const tags = file.includes("VL1") ? "vl1,datenzwerg" : "bass,datenzwerg"
  return `INSERT INTO patches
(user_id,name,type,engine_version,fx_type,lfo_type,octave,json,tags,is_public)
SELECT 1,${q(p.name)},${q(p.type)},${p.synth_version},
${q(p.fx_type)},${q(p.lfo_type)},${p.octave || 0},
${q(JSON.stringify(p))},${q(tags)},1
WHERE NOT EXISTS (
SELECT 1 FROM patches WHERE user_id=1 AND name=${q(p.name)}
);`
})

fs.writeFileSync("seed.generated.sql", rows.join("\n"))
console.log("Prepared " + rows.length + " Datenzwerg presets.")
