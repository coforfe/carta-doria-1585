"""Texto para el lector del sentido (prueba 3): la lectura v1 con las palabras en código como huecos numerados al azar.   python3 -I analisis/huecos_lector_sentido.py .
Escribe transcripcion/huecos_para_lector.txt (lo que ve el lector) y transcripcion/huecos_numeros.tsv (número y código, que no ve)."""
import random, re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); L = [l[5:] for l in (R / "transcripcion/lectura_v1.txt").read_text(encoding="utf-8").splitlines() if re.match(r"\d\.\d\d ", l)]
t = " ".join(L); t = re.sub(r"(\w)- (?=\w)", r"\1", t); t = re.sub(r"- (?=\{)", "-", t); t = t.replace("hizie(l)- re", "hiziere"); t = re.sub(r"\(.*?\)", "", t); t = re.sub(r"\[(.*?)\]", r"\1", t)
K = sorted(set(re.findall(r"\{(.+?)\}", t))); r = random.Random(20430004); N = list(range(1, len(K) + 1)); r.shuffle(N); D = dict(zip(K, N))
t = re.sub(r"\{(.+?)\}(\w*)", lambda m: f"[{D[m[1]]:02d}]" + (f"-{m[2]}" if m[2] else ""), t)
claro = {" [": None}
a = t.index("Vasse confirmando"); b = re.search(r"\[\d\d\]-as las que", t).start()
t = (t[:b].rstrip() + "\n\n(En castellano corriente:) Las galeras desta esquadra no parecen; pésame de la tardança, porque no puede ser que no hayan padecido mucho en tan larga nauegación, y aunque son muchas "
     "(cifra:) " + t[b:a].rstrip() + "\n\n(En castellano corriente:) Todo lo que es menester para la Real se toma fiado, y no se puede pagar la gente que sirbe en ella no hauiendo dinero, y assí no puedo dexar de suplicar a V. M.d que para ocasión tan precisa y forçosa sea seruido mandar que se prouea breuemente lo que es menester, como lo he suplicado otras uezes. (Cifra:) "
     + t[a:] + "\n\n(En castellano corriente:) Con ésta embío los duplicados de lo que escreuí a V. M.d a los vij y xiij deste. Aquí he uenido a tener la Pasqua, adonde me hallo tan cerca de Génoua, que por qualquiera ocasión puedo acudir allá en un día.\n")
(R / "transcripcion/huecos_para_lector.txt").write_text(t, encoding="utf-8")
(R / "transcripcion/huecos_numeros.tsv").write_text("".join(f"{D[k]:02d}\t{k}\n" for k in sorted(K, key=D.get)), encoding="utf-8"); print(len(K)); print(t)
