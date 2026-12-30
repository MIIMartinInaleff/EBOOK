"""Lee una exportación de Podio Ads, guarda un CSV y muestra solo lo importante.

Uso: python3 herramientas/podio.py <exportacion.json> <pais>
Si ya hay un CSV anterior de la misma búsqueda y país, muestra qué cambió.
"""
import csv, json, re, sys
from pathlib import Path

DEST = Path(__file__).resolve().parent.parent / "investigacion" / "podio"
CAMPOS = ["oferta", "anuncios", "dias", "nuevos_7_dias", "semaforo", "paginas", "formatos", "landing"]


def main(origen, pais):
    d = json.loads(Path(origen).read_text(encoding="utf-8"))
    slug = re.sub(r"[^a-z0-9]+", "-", f"{pais}-{d['busqueda']}".lower()).strip("-")
    momento = d["fecha"][:16].replace(":", "")
    salida = DEST / f"{slug}_{momento}.csv"
    previos = sorted(p for p in DEST.glob(f"{slug}_*.csv") if p.name < salida.name)
    ofertas = sorted(d["ofertas"], key=lambda o: -o["anuncios"])

    with salida.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(CAMPOS)
        for o in ofertas:
            fila = {**o, "paginas": " / ".join(o["paginas"]), "formatos": " ".join(f"{k}:{v}" for k, v in o["formatos"].items())}
            w.writerow([fila.get(c, "") for c in CAMPOS])

    def linea(o, extra=""):
        print(f"{o['anuncios']:>4} anuncios {o['dias']:>3} días {o['nuevos_7_dias']:>3} nuevos  {o['semaforo']:<8} {o['oferta']}{extra}")

    print(f"{salida.name}: {len(ofertas)} ofertas, {sum(o['anuncios'] for o in ofertas)} anuncios")
    print("\nPASAN O EN OBSERVACIÓN")
    for o in ofertas:
        if o["semaforo"] != "rojo":
            linea(o)
    print("\nJÓVENES QUE SUMAN (hasta 14 días, 4 o más nuevos)")
    for o in ofertas:
        if o["dias"] <= 14 and o["nuevos_7_dias"] >= 4:
            linea(o)
    print("\nPOR ANUNCIANTE (suma sus landings; 15 o más anuncios)")
    grupos = {}
    for o in ofertas:
        for pagina in set(o["paginas"]):
            grupos.setdefault(pagina, []).append(o)
    for pagina, os_ in sorted(grupos.items(), key=lambda g: -sum(o["anuncios"] for o in g[1])):
        total = sum(o["anuncios"] for o in os_)
        if total >= 15:
            nuevos = sum(o["nuevos_7_dias"] for o in os_)
            print(f"{total:>4} anuncios {max(o['dias'] for o in os_):>3} días {nuevos:>3} nuevos  {pagina} ({len(os_)} landings)")
    if previos:
        with previos[-1].open(encoding="utf-8") as f:
            antes = {r["oferta"]: int(r["anuncios"]) for r in csv.DictReader(f)}
        print(f"\nCAMBIOS contra {previos[-1].name} (depende de cuánto cargó Podio cada vez)")
        for o in ofertas:
            dif = o["anuncios"] - antes.get(o["oferta"], 0)
            if abs(dif) >= 3:
                linea(o, f"  ({dif:+d})" if o["oferta"] in antes else "  (nueva)")


if __name__ == "__main__":
    main(*sys.argv[1:3])
