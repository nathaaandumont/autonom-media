import sys
SHA="3c4d368ca700bbe9054f5094d95c9dbd3b7de6b6"
C=f"https://cdn.jsdelivr.net/gh/nathaaandumont/autonom-media@{SHA}/vente/"
ORDER="https://www.autonomfr.fr/commande"
BUNDLE = len(sys.argv)>1 and sys.argv[1]=="bundle"
F="font-family:IDB,Inter,sans-serif"
def cta(txt="Je récupère ce qui m'attend<span style=\"display:block;font-size:14px;font-weight:600;opacity:.9;margin-top:3px\">14,90 € · accès immédiat</span>", href=ORDER, big=True):
    return f'<a class="cta" href="{href}" style="display:block;text-align:center;background:#E30613;color:#fff;text-decoration:none;font-weight:800;font-size:{19 if big else 17}px;padding:{18 if big else 16}px 20px;border-radius:14px">{txt}</a>'
trust='<div style="display:flex;justify-content:center;gap:14px;flex-wrap:wrap;font-size:12.5px;color:#A8A8A8;margin-top:10px"><span>🔒 Paiement sécurisé</span><span>⚡ Accès immédiat</span><span>📱 Lisible sur téléphone</span></div>'
pay='<div style="text-align:center;font-size:12.5px;color:#8a8a8a;margin-top:8px">Carte bancaire · Apple Pay · Google Pay · Klarna (paiement via Stripe)</div>'
checks=["32 démarches officielles, pas à pas","Tes 11 priorités en premier : tu sais par où commencer","Liens officiels + 4 lettres prêtes à envoyer","Mises à jour gratuites chaque année"]
chk="".join(f'<div style="display:flex;gap:10px;align-items:flex-start"><span style="color:#E30613;font-weight:900">✓</span><span>{c}</span></div>' for c in checks)
badges=["Sans paperasse compliquée","30 min de check-up","100 % sources officielles","Mises à jour gratuites","Accès immédiat","Classé par priorité"]
bstr="".join(f'<span style="white-space:nowrap;padding:0 22px">✦ {b}</span>' for b in badges)
cards=[("c-prio","Tes 11 priorités","Les fiches qui rapportent le plus souvent, en premier."),("c-fiche","Des fiches claires","Pour qui, combien de temps, combien, et quoi faire."),("c-eco","4 économies quasi sûres","Abonnements, forfait, banque, électricité."),("c-cal","Le calendrier de ton argent","Toutes les dates limites, mois par mois."),("c-lettre","4 lettres prêtes","Tu complètes, tu envoies.")]
car="".join(f'<div style="flex:none;width:230px;scroll-snap-align:start"><img loading="lazy" decoding="async" src="{C}{k}.webp" alt="{t}" style="width:230px;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.35);display:block"><div style="font-weight:800;font-size:16px;margin-top:12px">{t}</div><div style="font-size:14px;color:#BDBDBD;margin-top:3px;line-height:1.35">{d}</div></div>' for k,t,d in cards)
ex=[("👶","Enfant en crèche (3 500 € de frais)","1 750 €","par an"),("🧹","Ménage à domicile (2 400 € dans l'année)","1 200 €","par an"),("✈️","Vol Paris–Rome arrivé 4 h en retard","250 €","par passager"),("💳","Compte + carte dans une banque à agences","67 €","par an, souvent gratuits ailleurs"),("🚆","Train arrivé 1 h 20 en retard (billet 80 €)","20 €","au moins")]
exs="".join(f'<div style="display:flex;align-items:center;gap:12px;padding:13px 0;border-bottom:1px solid #2a2a2a"><div style="font-size:24px;width:32px;text-align:center;flex:none">{e}</div><div style="flex:1;font-size:15px;line-height:1.3;color:#E6E6E6">{a}</div><div style="text-align:right;flex:none"><div style="{F};font-size:26px;line-height:1;color:#FF4D57">{v}</div><div style="font-size:11px;color:#A8A8A8;margin-top:3px">{s}</div></div></div>' for e,a,v,s in ex)
steps=[("1","Tu fais le check-up","30 minutes pour repérer ce qui te concerne."),("2","Tu suis les fiches","Étape par étape, avec le lien officiel."),("3","Tu récupères ce qui t'est dû","Et tu baisses tes factures pour de bon.")]
st="".join(f'<div style="display:flex;gap:14px;align-items:flex-start"><div style="width:38px;height:38px;flex:none;border-radius:50%;background:#E30613;color:#fff;{F};font-size:18px;display:flex;align-items:center;justify-content:center">{n}</div><div><div style="font-weight:800;font-size:17px">{t}</div><div style="font-size:15px;color:#555;margin-top:2px">{d}</div></div></div>' for n,t,d in steps)
deadlines=[("31 déc.","Dernier jour pour réclamer sur l'impôt payé en 2024."),("31 déc.","Dernier jour pour demander le chèque énergie 2026."),("3 ans","pour récupérer des charges trop payées ou des heures sup impayées.")]
dl="".join(f'<div style="display:flex;gap:12px;align-items:center;padding:10px 0;border-bottom:1px solid #2a2a2a"><div style="flex:none;width:80px;text-align:center;background:#FFD400;color:#0B0B0B;{F};font-size:15px;border-radius:8px;padding:6px 0">{a}</div><div style="font-size:15px;line-height:1.35;color:#E6E6E6">{b}</div></div>' for a,b in deadlines)
faq=[("C'est quoi exactement ?","Un guide pratique en PDF : 32 démarches officielles pour récupérer de l'argent ou faire valoir un droit, et 4 économies du quotidien. Chaque fiche explique quoi faire, clic par clic, avec le lien officiel."),
("Je reçois quoi, et quand ?","Un PDF de 59 pages au format téléphone, à télécharger juste après le paiement."),
("C'est pour moi ?","Si tu es salarié, locataire, parent, si tu voyages, ou si tu paies une banque, un forfait ou de l'électricité : oui. Chaque fiche te dit en une ligne si elle te concerne."),
("Combien je vais récupérer ?","Ça dépend de ta situation : on ne te promet pas un montant. Les chiffres du guide sont des plafonds, des barèmes ou des moyennes officielles. Commence par tes 11 priorités et les 4 économies."),
("Combien de temps ça prend ?","30 minutes pour le check-up. Puis 5 à 15 minutes par démarche."),
("C'est fiable ?","Chaque fiche est vérifiée sur les sites officiels, avec sa source et sa date de vérification."),
("Je dois payer autre chose ?","Non. Les démarches officielles sont gratuites. Aucun organisme officiel ne te fera payer pour récupérer ton argent."),
("Je peux le lire sur mon téléphone ?","Oui, il est fait pour ça. Tu peux le garder dans Fichiers ou Livres."),
("Et si les règles changent ?","Le guide est mis à jour chaque année. Tu reçois la nouvelle version gratuitement."),
("Je peux être remboursé ?","Non : c'est un contenu numérique livré tout de suite, tu renonces à la rétractation au paiement. Un souci de téléchargement ? Écris à contact@autonomfr.fr.")]
if BUNDLE:
    faq.insert(2,("C'est quoi le kit anti-frais bancaires ?","Un deuxième guide : 20 règles que ta banque ne te rappelle pas (plafonds de frais, rejets, carte, étranger), un calculateur Excel de tes frais et 8 lettres prêtes à envoyer. Tu l'ajoutes en un clic sur la page de paiement."))
fq="".join(f'<details style="border-bottom:1px solid #E3E3E3;padding:14px 0"><summary style="font-weight:700;font-size:16px;cursor:pointer">{q}</summary><p style="font-size:15px;line-height:1.5;margin:10px 0 0;color:#333">{a}</p></details>' for q,a in faq)
if BUNDLE:
    offers=f'''<section style="background:#0B0B0B;color:#fff;padding:46px 20px">
<div style="max-width:520px;margin:0 auto;display:flex;flex-direction:column;gap:16px">
<h2 style="{F};font-size:32px;line-height:1.05;margin:0;text-align:center">Choisis ta formule.</h2>
<div style="text-align:center;font-size:14px;color:#FFD400;font-weight:700">⏳ Prix de lancement : encore <span class="cd-full">…</span></div>
<div style="background:#1a1a1a;border:1px solid #333;border-radius:18px;padding:20px;display:flex;flex-direction:column;gap:12px">
<div style="font-weight:800;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:#A8A8A8">Le guide</div>
<div style="{F};font-size:46px;line-height:1">14,90 €</div><div style="font-size:13px;color:#A8A8A8;margin-top:-6px">puis 24,90 € à partir du 1er janvier</div>
<div style="font-size:15px;line-height:1.5;color:#E6E6E6">L'argent qui t'attend : 32 démarches, 4 économies, 4 lettres, le calendrier.</div>
{cta("Je prends le guide · 14,90 €",big=False)}
</div>
<div style="background:#1a1a1a;border:2px solid #FFD400;border-radius:18px;padding:20px;display:flex;flex-direction:column;gap:12px;position:relative">
<div style="position:absolute;top:-12px;right:16px;background:#FFD400;color:#0B0B0B;font-weight:800;font-size:12px;padding:4px 10px;border-radius:999px">LE PLUS COMPLET</div>
<div style="font-weight:800;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:#FFD400">Guide + Kit anti-frais bancaires</div>
<div style="display:flex;gap:14px;align-items:center"><img loading="lazy" src="{C}c-kit.webp" alt="Kit anti-frais bancaires" style="width:80px;border-radius:8px"><div><div style="{F};font-size:46px;line-height:1">24,80 €</div><div style="font-size:13px;color:#A8A8A8">le guide + le kit à 9,90 €</div></div></div>
<div style="font-size:15px;line-height:1.5;color:#E6E6E6">En plus : les 20 règles que ta banque ne te rappelle pas, un calculateur de tes frais et 8 lettres pour récupérer les frais facturés en trop.</div>
{cta("Je prends le guide + le kit",big=False)}
<div style="font-size:12.5px;color:#A8A8A8;text-align:center">Tu coches le kit sur la page de paiement, en un clic.</div>
</div>
{pay}
</div></section>'''
else:
    offers=f'''<section style="background:#0B0B0B;color:#fff;padding:46px 20px">
<div style="max-width:520px;margin:0 auto;display:flex;flex-direction:column;gap:14px;text-align:center">
<h2 style="{F};font-size:32px;line-height:1.05;margin:0">Le prix monte le 1er janvier.</h2>
<div style="font-size:14px;color:#FFD400;font-weight:700">⏳ Prix de lancement : encore <span class="cd-full">…</span></div>
<div style="{F};font-size:80px;line-height:1">14,90 €</div>
<div style="font-size:14px;color:#A8A8A8;margin-top:-6px">puis 24,90 € à partir du 1er janvier</div>
<div style="display:flex;flex-direction:column;gap:8px;font-size:16px;text-align:left;margin:6px 0">{chk}</div>
{cta()}{pay}
</div></section>'''
html=f'''<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin><link rel="preload" as="font" type="font/woff2" href="{C}IDB.woff2" crossorigin><link rel="preload" as="image" href="{C}mockup.webp">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap">
<style>
@font-face{{font-family:'IDB';src:url({C}IDB.woff2) format('woff2');font-display:swap}}
body{{margin:0;background:#0B0B0B}}
#av section{{margin-left:0!important;margin-right:0!important;max-width:none!important;width:auto!important;border-radius:0!important}}
#av{{text-align:left;margin:0 -10px!important;width:calc(100% + 20px)!important}} #av *{{box-sizing:border-box}}
.cta:hover{{background:#b8000c !important}}
.mq{{display:flex;width:max-content;animation:mq 28s linear infinite}}
@keyframes mq{{to{{transform:translateX(-50%)}}}}
.car{{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 20px 14px;-webkit-overflow-scrolling:touch}}
.car::-webkit-scrollbar{{display:none}}
@media (prefers-reduced-motion: no-preference){{
.rv{{opacity:0;transform:translateY(26px);transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1)}}
.rv.in{{opacity:1;transform:none}}
.hero-in{{opacity:0;transform:translateY(18px);animation:heroIn .8s cubic-bezier(.2,.7,.2,1) forwards}}
@keyframes heroIn{{to{{opacity:1;transform:none}}}}
.float{{opacity:1;animation:flt 4s ease-in-out infinite}}
@keyframes flt{{0%,100%{{transform:translateY(0) rotate(-1deg)}}50%{{transform:translateY(-10px) rotate(1deg)}}}}
.cta{{position:relative;overflow:hidden}}
.cta::after{{content:"";position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.35),transparent);animation:shine 3.2s ease-in-out infinite}}
@keyframes shine{{0%,60%{{left:-60%}}100%{{left:130%}}}}
}}
@media (prefers-reduced-motion: reduce){{.mq{{animation:none}}}}
</style>
<div id="av" style="font-family:Inter,system-ui,sans-serif;color:#0B0B0B;background:#fff;min-height:100vh">
<!-- BANDEAU -->
<div style="background:#E30613;color:#fff;text-align:center;font-weight:800;font-size:13px;padding:9px 12px;letter-spacing:.02em">⚡ Accès immédiat · Prix de lancement jusqu'au 31/12 · ⏳ <span class="cd-full">…</span></div>
<!-- HERO PRODUIT -->
<section style="background:#0B0B0B;color:#fff;padding:22px 20px 30px">
<div style="max-width:520px;margin:0 auto;display:flex;flex-direction:column;gap:14px">
<img src="{C}logo-blanc.webp" alt="AUTONOM" style="height:15px;width:auto;align-self:flex-start">
<img fetchpriority="high" width="640" src="{C}mockup.webp" alt="Le guide L'argent qui t'attend" style="width:66%;max-width:300px;align-self:center;margin-top:6px">
<div style="font-weight:800;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#FFD400">Guide pratique · PDF · 59 pages</div>
<h1 style="{F};font-weight:900;font-size:clamp(42px,12vw,62px);line-height:.98;margin:0">L'argent qui <span style="color:#E30613">t'attend</span></h1>
<p style="font-size:18px;line-height:1.4;margin:0;color:#E6E6E6">Récupère l'argent et les aides qui te reviennent. Baisse tes factures. <b style="color:#fff">Pas à pas, en partant des sources officielles.</b></p>
<div style="display:flex;align-items:baseline;gap:12px"><span style="{F};font-size:44px">14,90 €</span><span style="font-size:14px;color:#A8A8A8">puis 24,90 € le 1er janvier</span></div>
<div style="display:flex;flex-direction:column;gap:8px;font-size:16px;line-height:1.35;color:#E6E6E6">{chk}</div>
{cta()}{pay}
</div></section>
<!-- BADGES -->
<div style="background:#FFD400;color:#0B0B0B;overflow:hidden;font-weight:800;font-size:14px;padding:11px 0"><div class="mq">{bstr}{bstr}</div></div>
<!-- REVELATION -->
<section style="padding:46px 20px 20px">
<div style="max-width:520px;margin:0 auto">
<div style="font-weight:800;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#E30613">Chiffre officiel · Caisse des Dépôts</div>
<div style="{F};font-size:clamp(46px,13vw,70px);line-height:1;color:#0B0B0B;margin-top:8px">7,87 milliards</div>
<p style="{F};font-size:22px;line-height:1.2;margin:10px 0 0">d'euros oubliés dorment à la Caisse des Dépôts. <span style="color:#E30613">Une partie est peut-être à ton nom.</span></p>
<p style="font-size:17px;line-height:1.5;margin:16px 0 0">Et ce n'est qu'un début. Aides pas demandées, remboursements oubliés, frais payés en trop. L'argent ne revient jamais tout seul : chaque démarche est cachée sur un site différent.</p>
<p style="font-size:17px;line-height:1.5;margin:12px 0 0"><b>Alors on a fait le travail pour toi.</b> On a passé au crible les sites officiels (impôts, CAF, Service-public, Banque de France…) et on a tout rangé dans un seul guide, classé par priorité.</p>
</div></section>
<!-- CE QUE TU OBTIENS -->
<section style="background:#0B0B0B;color:#fff;padding:44px 0 34px">
<div style="max-width:520px;margin:0 auto;padding:0 20px"><h2 style="{F};font-size:32px;line-height:1.05;margin:0 0 6px">Ce que tu obtiens.</h2><div style="font-size:15px;color:#A8A8A8;margin-bottom:18px">Les vraies pages du guide. Fais glisser →</div></div>
<div style="max-width:560px;margin:0 auto"><div class="car">{car}</div></div>
</section>
<!-- EXEMPLES -->
<section style="background:#1a1a1a;color:#fff;padding:42px 20px">
<div style="max-width:520px;margin:0 auto">
<h2 style="{F};font-size:32px;line-height:1.05;margin:0 0 6px">La loi te doit <span style="color:#FF4D57">de l'argent.</span></h2>
<div style="font-size:14px;color:#A8A8A8;margin-bottom:8px">5 exemples tirés du guide.</div>
{exs}
<div style="margin-top:22px;background:#0B0B0B;border-radius:16px;padding:18px;text-align:center"><div style="font-size:15px;color:#E6E6E6">Tu prends les transports pour aller travailler ?</div><div style="{F};font-size:56px;line-height:1.05;color:#FF4D57;margin:6px 0">50 %</div><div style="font-size:15px;color:#E6E6E6">de ton abonnement, c'est ce que ton employeur doit te rembourser. C'est obligatoire.</div></div>
<div style="font-size:12px;color:#8a8a8a;margin-top:12px">Calculs faits avec les règles officielles et les moyennes 2026 de la Banque de France. Ton résultat dépend de ta situation.</div>
</div></section>
<!-- ETAPES -->
<section style="padding:44px 20px">
<div style="max-width:520px;margin:0 auto;display:flex;flex-direction:column;gap:18px">
<h2 style="{F};font-size:32px;line-height:1.05;margin:0">Simple comme 1, 2, 3.</h2>
{st}
<div style="background:#F3F3F3;border-radius:14px;padding:16px;font-size:15px;line-height:1.45"><b>Pas de méthode miracle.</b> Les vraies règles, les liens officiels, et l'ordre dans lequel les faire. Tu suis, tu récupères.</div>
{cta()}{trust}
</div></section>
{offers}
<!-- DELAIS -->
<section style="background:#1a1a1a;color:#fff;padding:40px 20px">
<div style="max-width:520px;margin:0 auto">
<h2 style="{F};font-size:30px;line-height:1.05;margin:0 0 8px">Attendre, <span style="color:#FFD400">ça coûte.</span></h2>
{dl}
<p style="{F};font-size:20px;line-height:1.2;margin:18px 0 0">Les délais, eux, n'attendent pas.</p>
</div></section>
<!-- FAQ -->
<section style="padding:40px 20px">
<div style="max-width:520px;margin:0 auto"><h2 style="{F};font-size:30px;line-height:1.05;margin:0 0 6px">Tes questions.</h2>{fq}
<div style="margin-top:22px">{cta()}</div></div></section>
<!-- BARRE -->
<div style="position:sticky;bottom:0;z-index:5;background:#0B0B0B;border-top:1px solid #2a2a2a;padding:10px 16px">
<div style="max-width:520px;margin:0 auto;display:flex;align-items:center;gap:12px">
<div style="flex:1;min-width:0"><div style="{F};font-size:20px;color:#fff;line-height:1">14,90 €</div><div style="font-size:12px;color:#FFD400;font-weight:700;margin-top:2px">⏳ encore <span class="cd-full">…</span></div></div>
<a class="cta" href="{ORDER}" style="flex:none;background:#E30613;color:#fff;text-decoration:none;font-weight:800;font-size:16px;padding:14px 18px;border-radius:10px">Je le veux</a>
</div></div>
<!-- FOOTER -->
<footer style="background:#0B0B0B;color:#A8A8A8;padding:30px 20px 38px">
<div style="max-width:520px;margin:0 auto;display:flex;flex-direction:column;gap:14px;font-size:13px">
<img src="{C}logo-blanc.webp" alt="AUTONOM" style="height:15px;width:auto;align-self:flex-start">
<div style="display:flex;gap:10px;flex-wrap:wrap">
<a href="https://www.instagram.com/autonomfr" style="display:flex;align-items:center;gap:8px;background:#1a1a1a;color:#fff;text-decoration:none;font-weight:700;font-size:13px;letter-spacing:.06em;padding:10px 14px;border-radius:999px"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"></rect><circle cx="12" cy="12" r="4"></circle><circle cx="17.5" cy="6.5" r="1" fill="#fff"></circle></svg>AUTONOM</a>
<a href="https://www.youtube.com/channel/UC4e0lPzSFNxAi6aatak_I8Q" style="display:flex;align-items:center;gap:8px;background:#1a1a1a;color:#fff;text-decoration:none;font-weight:700;font-size:13px;letter-spacing:.06em;padding:10px 14px;border-radius:999px"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="4"></rect><path d="M10 9l5 3-5 3z" fill="#fff"></path></svg>AUTONOM</a>
</div>
<div><a href="https://www.autonomfr.fr/mentions-legales" style="color:#D6D6D6">Mentions légales et confidentialité</a> · <span style="color:#8a8a8a">CGV affichées et acceptées au paiement</span></div>
</div></footer>
</div>
<script>(function(){{var end=new Date('2026-12-31T23:59:59+01:00').getTime();function u(){{var ms=Math.max(0,end-Date.now()),d=Math.floor(ms/864e5),h=Math.floor(ms%864e5/36e5),m=Math.floor(ms%36e5/6e4);var f=ms===0?'terminé':(d>0?d+' j '+h+' h '+m+' min':h+' h '+m+' min');document.querySelectorAll('.cd-full').forEach(function(e){{e.textContent=f}});}}u();setInterval(u,30000);}})();</script>
<script>(function(){{
var red=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if(red||!('IntersectionObserver' in window))return;
var root=document.getElementById('av');if(!root)return;var secs=root.querySelectorAll(':scope > section');var hero=secs[0];
if(hero){{[].forEach.call(hero.querySelectorAll(':scope > div > *'),function(e,i){{e.classList.add('hero-in');e.style.animationDelay=(i*0.09)+'s';}});
var m=hero.querySelector('img[fetchpriority]');if(m){{m.addEventListener('animationend',function(){{m.classList.add('float')}},{{once:true}});}}}}
var items=[];[].forEach.call(secs,function(s,si){{if(si===0)return;[].forEach.call(s.querySelectorAll(':scope > div > *'),function(e){{items.push(e);}});}});
items.forEach(function(e){{e.classList.add('rv');}});
var io=new IntersectionObserver(function(es){{es.forEach(function(en){{if(en.isIntersecting){{var e=en.target;var idx=[].indexOf.call(e.parentElement.children,e);e.style.transitionDelay=Math.min(idx*0.06,0.3)+'s';e.classList.add('in');io.unobserve(e);}}}});}},{{rootMargin:'0px 0px -8% 0px'}});
items.forEach(function(e){{io.observe(e);}});
setTimeout(function(){{[].forEach.call(document.querySelectorAll('.hero-in'),function(e){{e.style.opacity=1;e.style.transform='none';}});}},2500);
}})();</script>'''
open(sys.argv[2] if len(sys.argv)>2 else "/home/claude/vente2/page.html","w").write(html)
print(len(html))
