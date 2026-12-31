"""Render compact, transparent SVG diagrams for GitHub Markdown readers.

No Mermaid plugin, browser scripts, web fonts, or external services required.
"""
from pathlib import Path
from html import escape
import sys
import textwrap

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from eureka_registry.cli import load_registry, validate  # noqa: E402

OUT = ROOT / "assets" / "diagrams"
TEAL, BLUE, PURPLE, GOLD = "#168477", "#527cd1", "#9b68ca", "#b98544"
PALE = {TEAL:"#e7f4f0", BLUE:"#edf2ff", PURPLE:"#f3ebfb", GOLD:"#faf1e0"}
INK, LINE = "#253c36", "#819f94"

class Diagram:
    def __init__(self, w, h, title):
        self.lines = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title, quote=True)}">',
            f'<title>{escape(title)}</title>',
            '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#819f94"/></marker></defs>',
        ]
    def text(self, x, y, value, size=15, color=INK, anchor="middle", bold=False):
        self.lines.append(f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{600 if bold else 400}">{escape(value)}</text>')
    def line(self, path, dashed=False, arrow=True, color=LINE):
        self.lines.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"'+(' stroke-dasharray="4 5"' if dashed else '')+(' marker-end="url(#arrow)"' if arrow else '')+'/>')
    def node(self, x, y, w, h, title, color=TEAL, width=24, size=15, status=None):
        fill=PALE.get(color,"#f0f5f2")
        self.lines.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" stroke="{color}" stroke-width="1.2" fill="{fill}"/>')
        ls=textwrap.wrap(title,width,break_long_words=False,break_on_hyphens=False)
        step=size+3; usable=h-(14 if status else 0)
        center=y+usable/2-(len(ls)-1)*step/2+size*.33
        for i,l in enumerate(ls): self.text(x+w/2,center+i*step,l,size,bold=True)
        if status: self.text(x+w/2,y+h-9,status,10,"#456257")
    def save(self,name):
        (OUT/(name+".svg")).write_text("\n".join(self.lines+["</svg>",""]),encoding="utf-8")

def flow(name,title,labels,colors,cycle=False):
    n=len(labels); w=900; gap=27; nw=(w-20-(n-1)*gap)/n
    f=Diagram(w,106 if cycle else 76,title)
    for i in range(n-1):
        a=10+i*(nw+gap)+nw
        f.line(f"M {a} 36 H {a+gap-4}")
    if cycle:
        f.line(f"M {w-10-nw/2} 61 V 90 H {10+nw/2} V 64", True)
    for i,l in enumerate(labels):
        f.node(10+i*(nw+gap),12,nw,48,l,colors[i],24,16)
    f.save(name)

def benchmark():
    f=Diagram(900,122,"Decision policy, scientific environment, evaluation, and generalization")
    f.line("M 206 39 H 294")
    f.line("M 294 76 H 206")
    f.line("M 505 56 H 554")
    f.line("M 710 56 H 750",True)
    f.node(10,20,196,73,"Decision policy",PURPLE)
    f.node(294,20,211,73,"Scientific environment",BLUE)
    f.node(554,20,156,73,"Evaluation",TEAL)
    f.node(750,20,140,73,"Generalization",GOLD,20,14)
    f.text(250,31,"action",12,"#78968a")
    f.text(250,96,"feedback",12,"#78968a")
    f.save("scireason")

def registry():
    f=Diagram(900,122,"Registry validation generates the research graph and website data")
    f.line("M 205 61 H 330"); f.line("M 520 61 H 604 V 31 H 670")
    f.line("M 520 61 H 604 V 91 H 670")
    f.node(10,34,195,54,"Registry YAML",TEAL)
    f.node(330,34,190,54,"Validate",BLUE)
    f.node(670,10,220,42,"Research network",PURPLE)
    f.node(670,70,220,42,"Website data",TEAL)
    f.save("registry")

def connections(data):
    # Draw each relationship exactly once. Keep nodes and paths compact;
    # native Markdown tables provide the full status and relationship labels.
    ids={p["id"]:p for p in data["projects"]+data["laboratories"]}
    groups={}
    for r in data["relationships"]: groups.setdefault(r["target"],[]).append(r)
    sizes=[max(64,len(rs)*47+12) for rs in groups.values()]
    f=Diagram(900, sum(sizes)+28,"Relationships between scientific research assets and digital laboratories")
    y=14
    for (target,rs),height in zip(groups.items(),sizes):
        mid=y+height/2
        for i,r in enumerate(rs):
            cy=y+6+(height-12)/len(rs)*(i+.5)
            ty=mid if len(rs)==1 else mid-18+36*i/(len(rs)-1)
            f.line(f"M 340 {cy} C 408 {cy}, 489 {ty}, 557 {ty}",r["status"]=="proposed")
            f.node(10,cy-20,330,40,ids[r["source"]]["name"],PURPLE,40,13)
        target_record=ids[target]
        f.node(557,mid-27,333,54,target_record["name"],TEAL,38,14,target_record["status"].replace("-"," "))
        y+=height
    f.save("research-links")

def research_architecture(data):
    """Conceptual target architecture, not a statement of existing integration."""
    f=Diagram(900,380,"Four research capabilities connect through a shared experimental benchmark and environment interface to digital laboratories")
    # One shared bus connects research capabilities to benchmark + environment.
    programs=[
        ("Scientific perception & inference",TEAL),
        ("Scientific modeling & simulation",BLUE),
        ("Scientific reasoning & agency",PURPLE),
        ("Scientific learning & generalization",GOLD),
    ]
    pw=210; px=[10,233,456,679]
    for x,(name,color) in zip(px,programs):
        f.line(f"M {x+pw/2} 72 V 108",True,False)
    f.line("M 115 108 H 784",True,False)
    f.line("M 450 108 V 126",True)
    f.node(226,126,448,54,"SciReason-RL: compare scientific decision strategies",PURPLE,50,17)
    # Benchmark tasks use observations, actions, feedback; no claimed integrations.
    f.line("M 450 180 V 213",True)
    f.node(145,213,610,52,"Shared environment interface: observations · actions · outcomes · budgets",TEAL,66,16)
    f.line("M 450 265 V 287",True,False)
    by_id={lab["id"]:lab for lab in data["laboratories"]}
    labs=[(label,by_id[lab_id]["status"].replace("-"," ")) for lab_id,label in [
        ("synthetic-discovery-lab","Synthetic discovery"),
        ("electron-microscopy-lab","Electron microscopy"),
        ("photonics-lab","Computational photonics"),
        ("electrochemistry-lab","Electrochemistry"),
        ("materials-discovery-lab","Materials discovery"),
    ]]
    lw=166; lx=[10,188,366,544,722]
    f.line(f"M {lx[0]+lw/2} 287 H {lx[-1]+lw/2}",True,False)
    for x,(name,status) in zip(lx,labs):
        f.line(f"M {x+lw/2} 287 V 307",True)
        f.node(x,307,lw,58,name,BLUE,20,14,status)
    for x,(name,color) in zip(px,programs):
        f.node(x,10,pw,62,name,color,24,16)
    f.save("lab-architecture")


def microscopy_example():
    f=Diagram(900,150,"Illustrative proposed electron microscopy discovery loop: reconstruct spectral observations, choose a measurement, simulate or acquire the outcome, and use feedback")
    nodes=[
        (10,208,"EELSpecNet / spectral inference",TEAL),
        (234,208,"Select next measurement",PURPLE),
        (458,208,"Digital microscope",BLUE),
        (682,208,"New observation",TEAL),
    ]
    for x,w,name,color in nodes[:-1]:
        f.line(f"M {x+w} 42 H {x+w+15}",True)
    f.line("M 786 73 V 115 H 114 V 75",True)
    for x,w,name,color in nodes:
        f.node(x,12,w,60,name,color,25,16)
    f.text(450,137,"Update evidence and remaining budget",13,"#78968a")
    f.save("microscopy-example")


def development_path():
    f=Diagram(900,132,"Proposed research path from existing scientific tools to benchmark experiments, connected digital laboratories and cross-domain transfer")
    labels=[
        ("Scientific tools","existing foundations",TEAL),
        ("SciReason-RL","first benchmark",PURPLE),
        ("Connected digital labs","proposed integration",BLUE),
        ("Cross-domain transfer","long-term research",GOLD),
    ]
    for i,(name,caption,color) in enumerate(labels):
        x=10+i*223
        if i<3: f.line(f"M {x+208} 48 H {x+221}",True)
        f.node(x,15,208,66,name,color,24,16,caption)
    f.line("M 114 101 H 783",True,True)
    f.text(450,124,"Increasing evidence for generalizable scientific decision-making",13,"#78968a")
    f.save("research-path")


def opening_atlas(data):
    """Signature research atlas: original dark vector art, optimized for the README."""
    # This is the conceptual research organization: not a deployed system.
    W, H = 920, 762
    a=[
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
        '<title id="title">Eureka AI Labs: engineering scientific intelligence</title>',
        '<desc id="desc">Four complementary scientific research programs and five independent digital laboratories converge through shared research infrastructure and the proposed SciReason-RL benchmark toward generalizable scientific intelligence. This is a target research architecture, not a statement of completed integrations.</desc>',
        '<defs><linearGradient id="night" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#102a38"/><stop offset="1" stop-color="#0b1723"/></linearGradient><linearGradient id="goal" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#153a43"/><stop offset="1" stop-color="#123538"/></linearGradient><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#69b5ad"/></marker></defs>',
    ]
    def rect(x,y,w,h,fill,stroke=None,rx=12):
        a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="1.2"' if stroke else '')+'/>')
    def text(x,y,label,size=23,color="#edf7fa",weight=500,anchor="start",spacing=None):
        sp=f' letter-spacing="{spacing}"' if spacing is not None else ''
        a.append(f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}"{sp}>{escape(label)}</text>')
    def line(path,stroke="#477180",dash=False,arrow=False,width=1.8):
        a.append(f'<path d="{path}" fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"'+(' stroke-dasharray="5 6"' if dash else '')+(' marker-end="url(#arrow)"' if arrow else '')+'/>')
    def circle(x,y,r,color,stroke=None):
        a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"'+(f' stroke="{stroke}" stroke-width="1.5"' if stroke else '')+'/>')
    def icon(x,y,kind,color):
        a.append(f'<g transform="translate({x} {y})" fill="none" stroke="{color}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">')
        if kind=="perception":
            a.append('<path d="M11 3h7v5h-7z M14 8v9 M10 17h8 M18 11c9 3 10 15 1 19 M5 30h25 M12 26h11 M9 30v-4h12"/>')
        elif kind=="modeling":
            a.append('<ellipse cx="17" cy="17" rx="15" ry="7" transform="rotate(-35 17 17)"/><ellipse cx="17" cy="17" rx="15" ry="7" transform="rotate(35 17 17)"/><circle cx="17" cy="17" r="2.5" fill="'+color+'"/>')
        elif kind=="agency":
            a.append('<rect x="3" y="12" width="10" height="10" rx="2"/><rect x="23" y="2" width="8" height="8" rx="2"/><rect x="23" y="24" width="8" height="8" rx="2"/><path d="M13 17h6V6h4 M19 17v11h4"/>')
        else:
            a.append('<path d="M17 9v8 M7 26v-9h20v9"/><circle cx="17" cy="5" r="4"/><circle cx="7" cy="29" r="3.5"/><circle cx="27" cy="29" r="3.5"/>')
        a.append('</g>')
    rect(0,0,W,H,"url(#night)",None,20)
    # Original orbital mark, restrained and entirely vector.
    a.append('<g transform="translate(806 58)" fill="none" stroke="#61bfb1" stroke-width="1.6" opacity=".88"><ellipse rx="49" ry="21" transform="rotate(34)"/><ellipse rx="49" ry="21" transform="rotate(-34)"/><ellipse rx="21" ry="49"/><circle r="4.5" fill="#7bd8c7"/><circle cx="39" cy="-27" r="4" fill="#7bd8c7"/></g>')
    text(33,37,"EUREKA AI LABS",22,"#80d6c5",700,spacing="2")
    text(33,84,"Can AI learn to do science?",42,"#f2fafc",700)
    text(34,117,"Engineering scientific intelligence",23,"#b1cbd2",400)
    line("M 32 139 H 888","#2d4a58",width=1.2)

    text(34,168,"RESEARCH PROGRAMS",18,"#a7c1cc",700,spacing="1")
    text(486,168,"DIGITAL LABORATORIES",18,"#a7c1cc",700,spacing="1")
    text(34,192,"What we investigate",17,"#88a5b0",400)
    text(486,192,"Where we investigate",17,"#88a5b0",400)

    progs=[
        ("Scientific Perception","& Inference","#47ccb6","#12363a","perception"),
        ("Scientific Modeling","& Simulation","#72a6fa","#172e46","modeling"),
        ("Scientific Reasoning","& Agency","#c494ff","#2b2543","agency"),
        ("Scientific Learning","& Generalization","#efb660","#352d29","learning"),
    ]
    for i,(l1,l2,color,fill,kind) in enumerate(progs):
        y=207+i*64
        rect(32,y,402,57,fill,color,8)
        icon(48,y+11,kind,color)
        text(93,y+23,l1,21,"#edf7fa",600)
        text(93,y+46,l2,21,"#edf7fa",600)

    # The named domains are selected from the registry, not asserted as built.
    labs_by_id={lab["id"]:lab for lab in data["laboratories"]}
    lab_order=[
        ("electron-microscopy-lab","Electron microscopy"),
        ("photonics-lab","Computational photonics"),
        ("electrochemistry-lab","Electrochemistry"),
        ("materials-discovery-lab","Materials discovery"),
        ("synthetic-discovery-lab","Synthetic scientific discovery"),
    ]
    for i,(lab_id,label) in enumerate(lab_order):
        lab=labs_by_id[lab_id]
        y=207+i*51
        rect(486,y,402,43,"#162a37","#355260",8)
        circle(506,y+21.5,4.6,"#70c8b6" if lab["status"]=="in-development" else "#6c8794")
        text(522,y+27.5,label,20,"#e3eff3",500)

    # Structural relationship bus; dashed connectors mark the target integration.
    line("M 233 456 V 478 H 460 V 495","#5e9a9c",True,True)
    line("M 687 454 V 478 H 460","#5e9a9c",True)
    rect(102,497,716,64,"#142f3d","#527783",10)
    text(460,524,"Shared research infrastructure",25,"#f0f8fa",700,"middle")
    text(460,546,"Environments  ·  Agents  ·  Evaluation  ·  Reproducibility",18,"#a9c5cd",400,"middle")
    line("M 460 561 V 578","#69b5ad",True,True)
    rect(168,580,584,62,"#252b44","#9476d5",9)
    text(460,605,"SciReason-RL",26,"#e8dcff",700,"middle")
    text(460,628,"Proposed flagship scientific decision benchmark",17,"#cabce8",400,"middle")
    line("M 460 642 V 660","#69b5ad",True,True)
    rect(77,662,766,66,"url(#goal)","#4ab6a4",11)
    text(460,689,"Generalizable scientific intelligence",28,"#9ae4d5",700,"middle")
    text(460,713,"Learn to reason and act across scientific domains",18,"#cce4e2",400,"middle")
    text(460,748,"TARGET RESEARCH ARCHITECTURE  ·  INTEGRATIONS PROPOSED",12,"#9cb8c4",600,"middle",spacing="1.2")
    (OUT/"eureka-research-atlas.svg").write_text("\n".join(a+["</svg>",""]),encoding="utf-8")


def main():
    d=load_registry(ROOT)
    errors=validate(d)
    if errors: raise SystemExit("\n".join(errors))
    OUT.mkdir(parents=True,exist_ok=True)
    flow("discovery-loop","Scientific discovery loop",["Perceive","Model","Reason & act","Learn"],[TEAL,BLUE,PURPLE,GOLD],True)
    flow("perception","Scientific perception and inference workflow",["Measurements","Reconstruction & inference","Calibrated evidence"],[TEAL,TEAL,TEAL])
    flow("modeling","Scientific modeling and simulation workflow",["Physical assumptions","Simulation & prediction","Scientific validation"],[BLUE,BLUE,BLUE])
    flow("reasoning","Scientific reasoning and agency workflow",["Observations & budget","Plan & select action","Feedback & evaluation"],[PURPLE,PURPLE,PURPLE])
    flow("learning","Scientific learning and generalization workflow",["Training environments","Held-out task families","Transfer & reliability"],[GOLD,GOLD,GOLD])
    benchmark();registry();connections(d)
    research_architecture(d);microscopy_example();development_path()
    opening_atlas(d)

if __name__=="__main__": main()
