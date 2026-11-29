// Gera as apresentações "Intenção de Post - Janeiro" (Belvedere e Telésforo)
// Uso: NODE_PATH=<pasta com pptxgenjs>/node_modules node build.js
const pptxgen = require("pptxgenjs");
const path = require("path");
const A = (f) => path.join(__dirname, "assets", f);

const YELLOW = "FFFF00";
const GRAY = "999999";
const BODY = "Montserrat";

const INCC = "** Parcelas reajustadas semestralmente pelo INCC acumulado no período.";

// ---------------------------------------------------------------- helpers
const FMT = {
  carrossel: ["CARROSSEL", "FEED E", "STORIES"],
  estatico: ["ESTÁTICO", "FEED E", "STORIES"],
  reels: ["REELS", "FEED E", "STORIES"],
};

// estima altura (pt) de um texto em coluna de largura w (pol) a tamanho s
function estimate(paras, w, s, gap) {
  const cpl = (w * 72) / (0.6 * s);
  let lines = 0;
  paras.forEach((p) =>
    p.split("\n").forEach((l) => (lines += Math.max(1, Math.ceil(l.length / cpl))))
  );
  return lines * s * 1.22 + paras.length * gap;
}
function pickSize(cols, w, maxH, sizes, gap) {
  for (const s of sizes) {
    if (cols.every((c) => estimate(c, w, s, gap) <= maxH)) return s;
  }
  return sizes[sizes.length - 1];
}

// converte [{label, text}] em runs de texto (parágrafos separados por gap)
function runsFromParas(paras, size, gap) {
  const out = [];
  paras.forEach((p, pi) => {
    const lines = p.lines; // array de linhas; cada linha = array de runs {t,b}
    lines.forEach((line, li) => {
      line.forEach((r, ri) => {
        const last = ri === line.length - 1;
        const lastLine = li === lines.length - 1;
        out.push({
          text: r.t,
          options: {
            bold: !!r.b,
            ...(r.link ? { hyperlink: { url: r.link }, color: "0097A7", underline: { style: "sng", color: "0097A7" } } : {}),
            fontFace: BODY,
            fontSize: size,
            ...(r.link ? {} : { color: r.color || "000000" }),
            breakLine: last && !(pi === paras.length - 1 && lastLine),
            paraSpaceAfter: lastLine ? gap : 0,
          },
        });
      });
    });
  });
  return out;
}

const run = (t, b) => ({ t, b });

// ---------------------------------------------------------------- slides
function addCover(pres, subtitle, title2) {
  const s = pres.addSlide();
  s.background = { path: A("capa.jpg") };
  s.addText(
    [
      { text: "REDES SOCIAIS ", options: { bold: true, breakLine: false } },
      { text: subtitle, options: { bold: false, breakLine: true } },
      { text: title2, options: { bold: true } },
    ],
    {
      x: 0.2, y: 4.72, w: 9.2, h: 0.75, margin: 0, fontFace: BODY, fontSize: 15,
      color: YELLOW, valign: "top", isTextBox: true, paraSpaceAfter: 4,
    }
  );
}
function addDivider(pres, n, month, extra) {
  const s = pres.addSlide();
  s.background = { path: A("semana.jpg") };
  s.addText(month, {
    x: 0.53, y: 1.5, w: 6, h: 0.5, margin: 0, fontFace: BODY, fontSize: 22,
    bold: true, color: YELLOW, valign: "middle", isTextBox: true,
  });
  s.addText("SEMANA " + n, {
    x: 0.53, y: 2.0, w: 6, h: 0.85, margin: 0, fontFace: BODY, fontSize: 48,
    bold: true, color: YELLOW, valign: "middle", isTextBox: true,
  });
  if (extra) {
    const runs = [];
    if (extra.titulo) runs.push({ text: extra.titulo, options: { bold: true, color: YELLOW, fontSize: 14, breakLine: true, paraSpaceAfter: 6 } });
    (extra.linhas || []).forEach((l, k, arr) => {
      if (l.label) runs.push({ text: l.label + " ", options: { bold: true, color: "FFFFFF", fontSize: 10.5, breakLine: false } });
      runs.push({ text: l.text, options: { color: "FFFFFF", fontSize: 10.5, breakLine: k < arr.length - 1, paraSpaceAfter: 6 } });
    });
    s.addText(runs, { x: 0.53, y: 3.0, w: 3.9, h: 2.3, margin: 0, fontFace: BODY, valign: "top", isTextBox: true });
  }
}
function addEnd(pres) {
  const s = pres.addSlide();
  s.background = { path: A("fim.jpg") };
}

// ---------------------------------------------------------------- modelo Capanema
const BLUE = "1155CC";
const MAGENTA = "E91EE0";
const GRID = { type: "solid", pt: 1, color: "999999" };

function fmtCell(f, size) {
  const base = { fontFace: BODY, fontSize: size, color: "000000" };
  const L = (t, o = {}) => ({ text: t, options: { ...base, ...o } });
  if (f === "REELS")
    return [L("REELS", { breakLine: true }), L("Feed e Story", { underline: { style: "sng" } }), L(":", { breakLine: true }), L("1080x1920px")];
  const first = f === "ESTÁTICO" ? "ESTÁTICO" : "CARROSSEL";
  return [
    L(first, { breakLine: true }),
    L("Feed", { underline: { style: "sng" } }), L(": 1080x1440px", { breakLine: true }),
    L("Story", { underline: { style: "sng" } }), L(": 1080x1920px"),
  ];
}
function canaisCell(list, size) {
  const base = { fontFace: BODY, fontSize: size, color: "000000" };
  return list.map((c, i) => ({
    text: c.toUpperCase(),
    options: c === "TikTok"
      ? { ...base, bold: true, italic: true, color: MAGENTA, breakLine: i < list.length - 1 }
      : { ...base, breakLine: i < list.length - 1 },
  })).map((r) => { if (r.text === "TIKTOK") r.text = "TIKTOK"; return r; });
}

function contentParas(p) {
  const paras = [];
  if (p.conteudo) {
    paras.push({ lines: [[run("Conteúdo:", true), run(" " + p.conteudo)]] });
    return paras;
  }
  paras.push({ lines: [[run("Editoria:", true), run(" " + p.editoria)], [run("Tema:", true), run(" " + p.tema)]] });
  paras.push({ lines: [[run(p.desc)]] });
  if (p.texto) paras.push({ lines: [[run(p.texto.label, true), run(" " + p.texto.text)]] });
  if (p.ref) {
    const lines = [[{ t: p.ref.label, b: true, color: BLUE }, ...(p.ref.text ? [run(" " + p.ref.text)] : [])]];
    p.ref.urls.forEach((u, i) => {
      const line = [{ t: u, link: u }];
      if (i < p.ref.urls.length - 1) line.push(run(" e "));
      lines.push(line);
    });
    paras.push({ lines });
  }
  return paras;
}

function addWeek(pres, rows) {
  const s = pres.addSlide();
  s.background = { path: A("tabela.jpg") };
  const flat = (paras) => paras.map((q) => q.lines.map((l) => l.map((r) => r.t).join("")).join("\n"));
  const parasList = rows.map(contentParas);
  const height = (sz) =>
    0.4 + parasList.reduce((tot, ps) => tot + Math.max(0.95, estimate(flat(ps), 5.0, sz, 9) / 72 * 0.85 + 0.2), 0);
  let size = 7.5;
  for (const c of [10, 9.5, 9, 8.5, 8, 7.5]) { if (height(c) <= 5.1) { size = c; break; } }
  const hdr = (t) => ({
    text: t,
    options: { bold: true, align: "center", valign: "middle", fontFace: "Arial", fontSize: 12, color: "000000" },
  });
  const ctr = { align: "center", valign: "top", margin: [0.06, 0.05, 0.05, 0.05] };
  const table = [[hdr("CANAIS"), hdr("FORMATOS"), hdr("DATAS"), hdr("CONTEÚDO")]];
  rows.forEach((p, i) => {
    table.push([
      { text: canaisCell(p.canais, 10), options: ctr },
      { text: p.fmt ? fmtCell(p.fmt, 10) : "", options: ctr },
      { text: p.data.split("\n").map((t, k, a) => ({ text: t, options: { fontFace: BODY, fontSize: 10, color: "000000", breakLine: k < a.length - 1 } })), options: ctr },
      { text: runsFromParas(parasList[i], size, 9), options: { align: "left", valign: "top", margin: [0.06, 0.1, 0.05, 0.1] } },
    ]);
  });
  s.addTable(table, {
    x: 0, y: 0.02, w: 10, colW: [1.65, 1.96, 1.19, 5.2], rowH: [0.4].concat(rows.map(() => 0.95)),
    border: GRID, margin: [0.05, 0.05, 0.05, 0.05],
  });
}

// ---------------------------------------------------------------- dados
const FB = ["Facebook", "Instagram"];
const FBT = ["Facebook", "Instagram", "TikTok"];
const PH = { label: "Referência:", text: "[inserir referência]", urls: [] };
const W = [];

W.push({
  semana: 1,
  extra: { titulo: "04/01 | Comece 2027 na casa nova" },
  rows: [
    {
      canais: FB, fmt: "ESTÁTICO", data: "04/01\n16h", editoria: "Comercial",
      tema: "Portovenere: Conheça a última unidade",
      desc: "Uma imagem única e limpa da fachada ou de um ambiente do apartamento modelo do Portovenere, com texto curto sobre ela. A legenda apresenta a última unidade e convida para uma visita ainda em janeiro.",
      texto: { label: "Texto na imagem:", text: "A última unidade do Portovenere | Comece 2027 na casa nova | Agende sua visita" },
    },
    {
      canais: FBT, fmt: "REELS", data: "04/01\n19h", editoria: "Conexão/Comercial",
      tema: "Portovenere e Vietri: Possibilidades para 2027",
      desc: "Reels em motion com as perspectivas e os animatics dos dois empreendimentos, passando pelos ambientes e pelo lazer do Portovenere e do Vietri para mostrar as possibilidades de morar em cada um deles em 2027. Trilha sofisticada de cordas, sem piano. O fechamento traz as últimas unidades de cada empreendimento e o CTA para visita.",
      texto: { label: "Texto na capa:", text: "Comece 2027 na casa nova" },
      ref: PH,
    },
    {
      canais: FB, fmt: "CARROSSEL", data: "04/01\n21h", editoria: "Conexão/Comercial",
      tema: "Vietri: Férias sem sair de casa",
      desc: "Mostrar o lazer do Vietri como o lugar de passar as férias: espaço kids, piscina com prainha e espaço gourmet, em renders do pilotis, que é entregue mobiliado e equipado. O primeiro slide é a capa, com o título sobre um render do lazer. Os demais têm pouquíssimo texto e o último traz ÚLTIMAS UNIDADES e o CTA para visita.",
      texto: { label: "Texto na capa (slide 1):", text: "Férias sem sair de casa" },
      ref: PH,
    },
  ],
});
W.push({
  semana: 2,
  extra: { titulo: "11/01 | Comece 2027 na casa nova" },
  rows: [
    {
      canais: FB, fmt: "ESTÁTICO", data: "11/01\n16h", editoria: "Comercial",
      tema: "Vietri: Últimas unidades",
      desc: "Um estático comercial direto, com uma perspectiva da vista do living ou da fachada do Vietri e os dados essenciais sobre a imagem. A legenda traz o lazer completo e o CTA para agendar visita.",
      texto: { label: "Texto na imagem:", text: "Vietri, últimas unidades | A partir de 142 m² | 4 quartos, 2 suítes" },
    },
    {
      canais: FBT, fmt: "REELS", data: "11/01\n19h", editoria: "Técnica/Comercial",
      tema: "Vietri: O que já vem no apartamento",
      desc: "Reels informativo em motion, a partir do memorial descritivo do Vietri: elevador privativo direto no apartamento, porcelanato 120 x 120 cm, varanda gourmet com ponto para churrasqueira a gás, infraestrutura para ar-condicionado e carros elétricos (sem os equipamentos) e aquecimento solar com apoio a gás. Cada item entra com a perspectiva do ambiente correspondente e uma legenda curta na tela. Trilha de cordas, sem piano.",
      texto: { label: "Texto na capa:", text: "O que já vem no seu Vietri" },
      ref: PH,
    },
    {
      canais: FB, fmt: "CARROSSEL", data: "11/01\n21h", editoria: "Conexão/Comercial",
      tema: "Portovenere: Férias sem sair de casa",
      desc: "Mostrar o lazer do Portovenere na rotina de férias da família: espaço kids, playground, piscina com área gourmet integrada, academia e sauna, em renders do lazer. O primeiro slide é a capa, com o título sobre um render. Os demais têm pouquíssimo texto e o último traz a última unidade e o CTA para visita.",
      texto: { label: "Texto na capa (slide 1):", text: "Férias em família, sem sair de casa" },
      ref: PH,
    },
  ],
});
W.push({
  semana: 4,
  extra: { titulo: "25/01 | Bem-estar e endereço" },
  rows: [
    {
      canais: FB, fmt: "ESTÁTICO", data: "25/01\n16h", editoria: "Comercial",
      tema: "Portovenere: Localização ideal",
      desc: "O mapa do entorno do Portovenere, estilizado a partir do book, com o endereço no centro e alguns pontos próximos, como Colégio Santa Dorotéia, Supernosso, Verdemar, Decathlon BH Sul, Drogaria Araujo e Parque Mata das Borboletas. A legenda fala da calma da rua e da conveniência do bairro Sion, sem citar tempos de deslocamento antes de confirmar.",
      texto: { label: "Texto na imagem:", text: "Rua tranquila, tudo por perto | Portovenere, Sion" },
    },
    {
      canais: FBT, fmt: "REELS", data: "25/01\n19h", editoria: "Conexão/Comercial",
      tema: "Portovenere: Bem-estar em casa",
      desc: "Reels em motion com as perspectivas da academia e da sauna do Portovenere, mostrando a rotina de cuidar de si nas férias sem sair de casa. Movimentos lentos de câmera sobre as perspectivas, trilha de cordas sem piano e fechamento com a última unidade e o CTA para visita.",
      texto: { label: "Texto na capa:", text: "Academia e sauna sem sair de casa" },
      ref: PH,
    },
    {
      canais: FB, fmt: "CARROSSEL", data: "25/01\n21h", editoria: "Conexão/Comercial",
      tema: "Vietri: Receber bem",
      desc: "Mostrar o espaço gourmet, o salão de festas com cozinha de apoio e a varanda gourmet do Vietri como cenário para receber família e amigos, em renders do pilotis climatizado, entregue mobiliado e equipado. O primeiro slide é a capa, com o título sobre um render. Os demais têm pouquíssimo texto e o último traz ÚLTIMAS UNIDADES e o CTA para visita.",
      texto: { label: "Texto na capa (slide 1):", text: "Receber bem em casa" },
    },
  ],
});

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.title = "Intenção de Post - Janeiro";
  addCover(pres, "CAPANEMA", "INTENÇÃO DE POST");
  W.forEach((w) => {
    addDivider(pres, w.semana, "JANEIRO", w.extra);
    addWeek(pres, w.rows);
  });
  addEnd(pres);
  await pres.writeFile({ fileName: path.join(__dirname, "INTENCAO_CAPANEMA_JANEIRO.pptx") });
  console.log("ok");
})();
