(() => {
  "use strict";
  const data = window.EUREKA_DATA;
  if (!data) return;
  const NS = "http://www.w3.org/2000/svg";
  const svg = document.querySelector("#network-svg");
  const detail = document.querySelector("#network-detail");
  const filters = document.querySelector("#filters");
  const index = new Map([...data.projects, ...data.laboratories].map(item => [item.id, item]));
  const programs = new Map(data.programs.map(item => [item.id, item]));
  const readable = value => value.replaceAll("-", " ");
  let selectedProgram = "all";
  const svgEl = (tag, attrs = {}, text) => {
    const el = document.createElementNS(NS, tag);
    Object.entries(attrs).forEach(([key, value]) => el.setAttribute(key, String(value)));
    if (text !== undefined) el.textContent = text;
    return el;
  };
  const element = (tag, text, cls) => {
    const e = document.createElement(tag);
    if (text) e.textContent = text;
    if (cls) e.className = cls;
    return e;
  };
  function showDetail(item, links) {
    detail.replaceChildren(element("p", "Research record", "eyebrow"), element("h3", item.name),
      element("p", readable(item.status)), element("p", item.description || item.domain || ""));
    if (links.length) {
      const list = element("ul");
      links.forEach(r => {
        const direction = r.source === item.id ? "→ " : "← ";
        const other = index.get(r.source === item.id ? r.target : r.source);
        list.append(element("li", direction + other.name + " · " + readable(r.kind) + " (" + r.status + ")"));
      });
      detail.append(list);
    } else {
      detail.append(element("p", "No relationships recorded in this view."));
    }
  }
  function wrap(text, width) {
    const lines = [];
    for (const word of text.split(" ")) {
      const n = lines.length - 1;
      if (n >= 0 && lines[n].length + word.length + 1 <= width) lines[n] += " " + word;
      else lines.push(word);
    }
    return lines;
  }
  function draw() {
    svg.replaceChildren(svgEl("title", {id:"network-title"}, "Research assets and their recorded connections to projects and laboratories"));
    const items = data.projects.filter(p => selectedProgram === "all" || p.primary_program === selectedProgram || p.secondary_programs.includes(selectedProgram));
    const sourceIds = new Set(items.map(p => p.id));
    const links = data.relationships.filter(r => sourceIds.has(r.source));
    const targets = [...new Set(links.map(r => r.target))].map(id => index.get(id));
    const height = Math.max(240, 48 + Math.max(items.length, targets.length) * 66);
    svg.setAttribute("viewBox", "0 0 860 " + height);
    svg.append(svgEl("text", {x:14,y:24,class:"graph-column-label"}, "RESEARCH ASSETS"),
      svgEl("text",{x:516,y:24,class:"graph-column-label"},"RELATED PROJECTS / LABS"));
    const left = new Map(), right = new Map();
    items.forEach((item,i) => left.set(item.id, 45+i*66));
    targets.forEach((item,i) => right.set(item.id, 45+i*(height-58)/Math.max(1,targets.length)));
    const edgeGroup = svgEl("g", {"aria-hidden":"true"});
    for (const r of links) {
      const a = left.get(r.source)+27, b=right.get(r.target)+27;
      edgeGroup.append(svgEl("path", {d:`M344 ${a} C425 ${a}, 438 ${b}, 516 ${b}`, class:"svg-edge "+(r.status==="proposed"?"svg-edge-proposed":"")}));
    }
    svg.append(edgeGroup);
    function node(item,x,y) {
      const g = svgEl("g",{class:"svg-node",tabindex:"0",role:"button","aria-label":item.name+", "+readable(item.status)});
      g.append(svgEl("rect",{x,y,width:330,height:54}));
      if (item.primary_program && programs.has(item.primary_program)) {
        g.append(svgEl("rect",{x:x+1,y:y+1,width:4,height:52,style:"fill:"+programs.get(item.primary_program).color+";stroke:none;rx:0"}));
      }
      const lines=wrap(item.name,36);
      lines.slice(0,2).forEach((line,i)=>g.append(svgEl("text",{x:x+12,y:y+17+i*15,"font-weight":"600"},line)));
      g.append(svgEl("text",{x:x+12,y:y+46,class:"svg-status"},readable(item.status)));
      const activate=()=> {
        svg.querySelectorAll(".selected").forEach(n=>n.classList.remove("selected"));
        g.classList.add("selected");
        showDetail(item,links.filter(r=>r.source===item.id || r.target===item.id));
      };
      g.addEventListener("click",activate);
      g.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();activate();}});
      svg.append(g);
    }
    items.forEach(p=>node(p,14,left.get(p.id)));
    targets.forEach(p=>node(p,516,right.get(p.id)));
    if (!targets.length) svg.append(svgEl("text",{x:516,y:80,class:"no-links"},"No connections recorded yet."));
    detail.replaceChildren(element("p","Research network","eyebrow"),element("h3",selectedProgram==="all"?"All research programs":programs.get(selectedProgram).name),element("p",items.length+" research assets · "+links.length+" recorded links"),element("p","Select a research asset or laboratory to view its relationships."));
  }
  function select(program) {
    selectedProgram=program;
    filters.querySelectorAll("button").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.program===program)));
    draw();
  }
  const short = ["Perception", "Modeling", "Reasoning", "Learning"];
  [{id:"all",name:"All programs"},...data.programs.map((p,i)=>({id:p.id,name:short[i]||p.name}))].forEach(p=>{
    const button=element("button",p.name);
    button.type="button"; button.dataset.program=p.id;
    button.setAttribute("aria-pressed",String(p.id==="all"));
    button.addEventListener("click",()=>select(p.id));
    filters.append(button);
  });
  const labList=document.querySelector("#lab-list");
  data.laboratories.forEach(l=>{
    const article=element("article","","lab");
    article.append(element("h3",l.name),element("p",l.domain),element("span",readable(l.status),"lab-status"));
    labList.append(article);
  });
  draw();
})();
