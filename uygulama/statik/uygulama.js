"use strict";

const $ = (s) => document.querySelector(s);
const form = $("#form"), soru = $("#soru"), gonder = $("#gonder"), durum = $("#durum");
const sonuc = $("#sonuc"), cevapKutu = $("#cevap"), kaynakListe = $("#kaynaklar");
let sonSorguId = null;

soru.addEventListener("input", () => { $("#sayac").textContent = `${soru.value.length} / 1000`; });
soru.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) form.requestSubmit();
});

function kacis(s) {
  return s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

// Model çıktısındaki basit Markdown'ı (paragraf, liste, kalın, başlık) güvenli biçimde HTML'e çevirir.
function satirIci(s) {
  return kacis(s)
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
    .replace(/\[?Kaynak (\d+)\]?/g, (m, n) => `<a class="kaynak-ref" href="#kaynak-${n}" data-n="${n}">${m}</a>`);
}

function markdown(metin) {
  const bloklar = [];
  let liste = null;
  const listeyiKapat = () => { if (liste) { bloklar.push(`<${liste.tur}>${liste.ogeler.join("")}</${liste.tur}>`); liste = null; } };
  for (const ham of metin.split(/\r?\n/)) {
    const satir = ham.trim();
    const madde = satir.match(/^[-*•]\s+(.*)$/), sirali = satir.match(/^\d+[.)]\s+(.*)$/);
    if (madde || sirali) {
      const tur = madde ? "ul" : "ol";
      if (!liste || liste.tur !== tur) { listeyiKapat(); liste = { tur, ogeler: [] }; }
      liste.ogeler.push(`<li>${satirIci((madde || sirali)[1])}</li>`);
      continue;
    }
    listeyiKapat();
    if (!satir) continue;
    const baslik = satir.match(/^#{1,6}\s+(.*)$/);
    bloklar.push(baslik ? `<p><strong>${satirIci(baslik[1])}</strong></p>` : `<p>${satirIci(satir)}</p>`);
  }
  listeyiKapat();
  return bloklar.join("");
}

function sayfa(k) {
  if (k.sayfa_baslangic == null) return "";
  return k.sayfa_baslangic === k.sayfa_bitis ? `s. ${k.sayfa_baslangic}` : `s. ${k.sayfa_baslangic}–${k.sayfa_bitis}`;
}

function kaynakKarti(k) {
  const li = document.createElement("li");
  li.id = `kaynak-${k.sira}`;
  const yer = [k.madde_no && k.madde_no !== "0" ? `Madde ${k.madde_no}` : null,
               k.fikra_no ? `fıkra ${k.fikra_no}` : null].filter(Boolean).join(", ");
  const ust = [k.belge_kisa_ad, sayfa(k), `benzerlik ${Number(k.skor).toFixed(3)}`].filter(Boolean).join(" · ");
  const pdf = k.kaynak_url ? `\n\n<a href="${kacis(k.kaynak_url)}" target="_blank" rel="noopener noreferrer">Belgenin resmî metni ↗</a>` : "";
  li.innerHTML = `<details>
    <summary><span class="baslik">[Kaynak ${k.sira}] ${kacis(k.belge_ad)}${yer ? " — " + kacis(yer) : ""}${k.baslik ? " — " + kacis(k.baslik) : ""}</span>
      <span class="ust">${kacis(ust)}</span></summary>
    <div class="govde">${kacis(k.metin)}${pdf}</div>
  </details>`;
  return li;
}

function kaynagaGit(n) {
  const li = document.getElementById(`kaynak-${n}`);
  if (!li) return;
  const d = li.querySelector("details");
  document.querySelectorAll("#kaynaklar details").forEach((x) => x.classList.remove("isaretli"));
  d.open = true;
  d.classList.add("isaretli");
  li.scrollIntoView({ behavior: "smooth", block: "center" });
}

cevapKutu.addEventListener("click", (e) => {
  const a = e.target.closest("a.kaynak-ref");
  if (a) { e.preventDefault(); kaynagaGit(a.dataset.n); }
});

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const metin = soru.value.trim();
  if (!metin) return;
  gonder.disabled = true;
  durum.className = "";
  durum.textContent = "Mevzuatta aranıyor ve cevap yazılıyor…";
  try {
    const yanit = await fetch("/api/sor", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ soru: metin }),
    });
    const veri = await yanit.json().catch(() => ({}));
    if (!yanit.ok) throw new Error(typeof veri.detail === "string" ? veri.detail : `Sunucu hatası (${yanit.status})`);
    sonSorguId = veri.sorgu_id;
    cevapKutu.innerHTML = markdown(veri.cevap || "(Boş cevap)");
    kaynakListe.replaceChildren(...veri.kaynaklar.map(kaynakKarti));
    document.querySelectorAll("#geri button").forEach((b) => { b.disabled = false; b.removeAttribute("aria-pressed"); });
    $("#geri-durum").textContent = "";
    sonuc.hidden = false;
    durum.textContent = `${(veri.sure_arama_sn + veri.sure_model_sn).toFixed(1)} sn · ${veri.model}`;
  } catch (hata) {
    durum.className = "hata";
    durum.textContent = hata.message || "Bir hata oluştu.";
  } finally {
    gonder.disabled = false;
  }
});

document.querySelectorAll("#geri button").forEach((b) => b.addEventListener("click", async () => {
  if (sonSorguId == null) return;
  const yanit = await fetch("/api/geri-bildirim", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ sorgu_id: sonSorguId, deger: Number(b.dataset.deger) }),
  });
  if (yanit.ok) {
    document.querySelectorAll("#geri button").forEach((x) => { x.disabled = true; });
    b.setAttribute("aria-pressed", "true");
    $("#geri-durum").textContent = "Teşekkürler.";
  }
}));
