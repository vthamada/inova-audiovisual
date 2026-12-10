// Grava o registro JSON de uma imagem gerada, no formato do LEIA-ME-CODEX.md.
// Uso: node registrar.mjs --png <arquivo.png> --pedido pedido-005 --imagem 005-F1-a
//        --prompt-file <prompt.txt> [--ref <arquivo>]... [--modelo "<texto>"] [--obs "<texto>"]
import { createHash } from "node:crypto";
import { readFileSync, writeFileSync, existsSync } from "node:fs";
import { spawnSync } from "node:child_process";

const a = process.argv.slice(2), refs = [], o = {};
for (let i = 0; i < a.length; i += 2) {
  const k = a[i].replace(/^--/, ""), v = a[i + 1];
  if (v === undefined) throw new Error(`falta valor para ${a[i]}`);
  if (k === "ref") refs.push(v); else o[k] = v;
}
for (const k of ["png", "pedido", "imagem", "prompt-file"]) if (!o[k]) throw new Error(`falta --${k}`);
const sha = (f) => createHash("sha256").update(readFileSync(f)).digest("hex");
let versao = "codex-cli (versão não lida)";
const v = spawnSync("codex", ["--version"], { encoding: "utf8", shell: false });
if (v.status === 0 && v.stdout.trim()) versao = v.stdout.trim();
const json = o.png.replace(/\.png$/i, ".json");
if (existsSync(json)) throw new Error(`já existe ${json}; não sobrescrevo`);
const reg = {
  pedido: o.pedido,
  imagem: o.imagem,
  ferramenta: `Codex CLI via skill inova-codex-imagegen (${o.codex || versao})`,
  modelo: o.modelo || "gerador de imagem embutido do Codex (modelo não informado pela CLI)",
  data: new Date().toISOString().slice(0, 10),
  prompt_final: readFileSync(o["prompt-file"], "utf8").trim(),
  imagens_de_entrada: refs.map((f) => ({ arquivo: f, sha256: sha(f) })),
  sha256: sha(o.png),
  observacoes: o.obs || "",
};
writeFileSync(json, JSON.stringify(reg, null, 2) + "\n");
console.log(JSON.stringify({ ok: true, json, sha256: reg.sha256 }));
