# -*- coding: utf-8 -*-
"""Contenu du site aspirateur. Les prix viennent de data/prix.json (relevé daté)."""

SITE = {
    "name": "Aspirateur Maroc",
    "tagline": "Aspirateurs : guides d'achat, prix relevés, entretien",
    "domain": "aspirateur.tmbtpstudio.com",
    "base": "https://aspirateur.tmbtpstudio.com",
    "email": "hello@tmbtpstudio.com",
}

PAGES = []

# ---------------------------------------------------------------- ACCUEIL
PAGES.append(dict(
    slug="index.html",
    path="/",
    kicker="Guides d'achat",
    title="Aspirateur au Maroc : lequel acheter selon votre logement (2026)",
    h1="Choisir un aspirateur au Maroc selon votre sol, pas selon la fiche technique",
    description="Balai sans fil, traîneau filaire, laveur ou robot : quel aspirateur pour un appartement marocain, avec des prix relevés en dirhams chez les revendeurs en décembre 2026.",
    date="22 décembre 2026",
    read="6 min",
    meta=False,
    body="""
<p class="lede">Un aspirateur s'achète pour un sol, une surface et une corvée qu'on veut arrêter de faire à la main. Les fiches produit parlent de watts et d'aéro-watts, rarement de ce qui décide à l'usage : le poids, l'autonomie réelle, et la facilité à trouver un filtre ou une batterie au Maroc. Cette page tranche entre les quatre familles avec des prix datés.</p>

<div class="cards">
  <div class="card"><h3>Appartement, carrelage et quelques tapis</h3><p>Un balai sans fil suffit pour le quotidien : 599 à 1 499 DH pour les modèles courants, 1 999 DH et plus pour les marques. Léger, rapide, sans cordon.</p></div>
  <div class="card"><h3>Grande surface, tapis, puissance</h3><p>Un traîneau filaire aspire plus fort et ne s'arrête jamais en panne de batterie : 399 à 1 999 DH selon la marque et la filtration.</p></div>
  <div class="card"><h3>Sols lavés et tapis shampooinés</h3><p>Un laveur aspire et lave en même temps : 3 499 à 5 999 DH. À réserver aux maisons avec beaucoup de sol dur ou d'animaux.</p></div>
</div>

<h2>La question à se poser avant le budget</h2>
<p>Deux informations décident de tout : la part de tapis et de moquette dans votre logement, et la surface à traiter d'un seul coup. Un balai sans fil est imbattable sur du carrelage et des escaliers, et décevant sur un grand tapis épais. Un traîneau filaire fait l'inverse.</p>

{prix_categories}

<h2>Les guides</h2>
<div class="cards">
  <div class="card"><h3><a href="/guides/quel-aspirateur-choisir-maroc.html">Quel aspirateur choisir</a></h3><p>Balai, traîneau, laveur ou robot : ce qui compte à l'usage, et les chiffres de fiche qu'on peut ignorer.</p></div>
  <div class="card"><h3><a href="/guides/prix-aspirateurs-maroc.html">Prix relevés au Maroc</a></h3><p>Vingt-six lignes, leur prix en dirhams, l'enseigne et la date du relevé. Sans prix inventés.</p></div>
  <div class="card"><h3><a href="/guides/balai-ou-traineau.html">Balai ou traîneau</a></h3><p>La décision selon votre sol, votre surface et vos escaliers, avec le budget de chaque option.</p></div>
  <div class="card"><h3><a href="/guides/entretien-aspirateur-filtres.html">Entretien et filtres</a></h3><p>Ce qui use un aspirateur en premier, comment laver un filtre, et pourquoi une batterie meurt avant le moteur.</p></div>
  <div class="card"><h3><a href="/guides/acheter-aspirateur-maroc.html">Acheter au Maroc</a></h3><p>Garantie, pièces, filtres et batteries : la liste à vérifier avant de payer, et ce qui se trouve vraiment ici.</p></div>
</div>

<h2>Dernier relevé de prix</h2>
<p>Notre relevé le plus récent date du <strong>{releve}</strong>. Il couvre les balais sans fil, les traîneaux filaires, deux laveurs et deux robots, chez Electroplanet, Marjane Mall et Bricoma. Les promotions changent vite : une fiche peut bouger d'un jour à l'autre, c'est pourquoi chaque ligne porte sa date.</p>
<p><a href="/guides/prix-aspirateurs-maroc.html">Voir le relevé complet</a></p>

<h2>Comment nous travaillons</h2>
<ul>
  <li><strong>Prix datés.</strong> Chaque montant vient d'une page publique de revendeur marocain, lue à la date indiquée. Nous n'affichons aucun prix que nous n'avons pas vu.</li>
  <li><strong>Pas de classement payant.</strong> Aucun commerçant ne paie pour figurer ici.</li>
  <li><strong>Liens.</strong> Les liens renvoient vers les pages des revendeurs dont nous citons les prix. Aucune commission ne nous est versée aujourd'hui.</li>
</ul>
"""))

# ---------------------------------------------------------------- GUIDE 1
PAGES.append(dict(
    slug="quel-aspirateur-choisir-maroc.html",
    path="/guides/quel-aspirateur-choisir-maroc.html",
    kicker="Guide d'achat",
    title="Quel aspirateur acheter au Maroc ? Le guide par usage (2026)",
    h1="Quel aspirateur acheter au Maroc : la décision par usage",
    description="Balai sans fil, traîneau filaire, laveur ou robot : comment choisir un aspirateur pour un appartement ou une maison au Maroc, avec les prix relevés en décembre 2026.",
    date="22 décembre 2026",
    read="9 min",
    body="""
<p class="lede">Quatre familles d'aspirateurs se partagent les rayons marocains, et elles ne servent pas à la même chose. Le choix se joue sur trois questions : quelle part de votre sol est couverte de tapis, quelle surface vous voulez traiter sans vous arrêter, et acceptez-vous de tirer un cordon. Les prix vont de 399 à 6 499 DH.</p>

<h2>1. Le balai sans fil : le choix par défaut en appartement</h2>
<p>C'est l'appareil qu'on sort pour dix minutes, sans dérouler de cordon. Sur du carrelage, du marbre ou du parquet, avec quelques tapis fins, il fait le travail mieux qu'un traîneau parce qu'on l'utilise plus souvent.</p>
<p>Ses limites sont connues : l'autonomie annoncée est mesurée en mode éco, et tombe souvent de moitié en mode turbo ; le bac se remplit vite ; et sur un tapis épais, la brosse manque de puissance d'arrachement. Comptez 599 à 1 499 DH pour les modèles courants au Maroc, et 1 999 DH et plus pour les marques établies.</p>

<h2>2. Le traîneau filaire : la puissance et l'endurance</h2>
<p>Il aspire plus fort, il ne s'arrête jamais pour se recharger, et son bac ou son sac contient beaucoup plus. Sur une grande surface, de la moquette, ou une maison avec des animaux, c'est encore lui qui fait la différence.</p>
<p>Ce qu'il coûte en échange : le cordon à déplacer de prise en prise, le poids à tirer, et le bruit. Au Maroc, les traîneaux relevés vont de 399 DH pour un modèle d'entrée de gamme à 2 499 DH pour un modèle haut de gamme avec filtration fine.</p>

<h2>3. Le laveur : aspirer et laver en même temps</h2>
<p>Il projette de l'eau propre, brosse, et aspire l'eau sale. C'est l'appareil des sols durs très sales et des tapis, mais il faut accepter de le nettoyer après chaque usage, et son prix est d'une autre catégorie : 3 499 à 5 999 DH pour les modèles relevés.</p>
<p>À éviter si vous cherchez un appareil polyvalent : un laveur lave bien et aspire moyennement, et il ne remplace pas un balai pour un passage rapide.</p>

<h2>4. Le robot : le quotidien automatique</h2>
<p>Il ne remplace pas un aspirateur, il évite que la poussière s'installe. Sur un appartement dégagé, un robot qui tourne tous les jours change la donne ; dans un logement encombré, il se coince et vous le portez plus que vous ne l'utilisez.</p>
<p>Les deux robots relevés au Maroc le 22 décembre 2026 coûtent 4 999 DH et 6 499 DH. C'est le prix d'un balai, d'un traîneau et d'un laveur réunis : à réserver à un usage quotidien réel.</p>

<h2>5. Les chiffres de la fiche, et ceux qui comptent</h2>
<ul>
  <li><strong>Watts</strong> : consommation électrique, pas puissance d'aspiration. Un appareil de 900 W peut aspirer moins bien qu'un de 700 W mieux conçu.</li>
  <li><strong>Aéro-watts (AW)</strong> : c'est la mesure de l'aspiration réelle, quand le fabricant la donne. C'est le chiffre à comparer, pas les watts.</li>
  <li><strong>Autonomie</strong> : toujours annoncée en mode éco. Comptez la moitié en mode normal sur un balai.</li>
  <li><strong>Filtration HEPA</strong> : utile en cas d'allergie. Un filtre HEPA se remplace, il ne se lave pas indéfiniment.</li>
  <li><strong>Poids</strong> : au-delà de 3 kg, un balai devient fatigant à porter d'une pièce à l'autre, surtout en hauteur.</li>
  <li><strong>Bruit</strong> : au-delà de 80 dB, on hésite à le sortir le soir. C'est un vrai critère en appartement.</li>
</ul>

<h2>6. Ce que ça donne, en dirhams</h2>
<p>Pour un appartement de 80 m² avec carrelage et deux tapis : un balai sans fil entre 599 et 1 499 DH règle le quotidien. Pour une maison de 150 m² avec moquette : un traîneau filaire entre 699 et 1 999 DH. Pour les deux : le balai d'abord, le traîneau ensuite, dans cet ordre.</p>

<h2>7. Avant de payer, cinq vérifications</h2>
<ol>
  <li>La batterie est-elle amovible, et combien coûte une batterie de rechange au Maroc ?</li>
  <li>Les filtres et les sacs se trouvent-ils ici, ou faut-il commander à l'étranger ?</li>
  <li>Le bac ou le sac fait-il au moins un litre, pour ne pas le vider trois fois par pièce ?</li>
  <li>Quelle garantie, et où se fait le service après-vente ?</li>
  <li>Le prix affiché est-il celui du jour ? Sur ce rayon, les remises de 20 à 50 % sont courantes.</li>
</ol>

<div class="note">
<strong>Notre règle</strong>
Aucun prix de cette page n'est estimé. Chaque montant vient d'une fiche de revendeur marocain lue le 22 décembre 2026, et la date est indiquée sur la page de relevé.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 2
PAGES.append(dict(
    slug="prix-aspirateurs-maroc.html",
    path="/guides/prix-aspirateurs-maroc.html",
    kicker="Relevé de prix",
    title="Prix des aspirateurs au Maroc : relevé daté de décembre 2026",
    h1="Prix des aspirateurs au Maroc, relevé du 22 décembre 2026",
    description="Vingt-six aspirateurs avec leur prix en dirhams, l'enseigne et la date du relevé : balais sans fil, traîneaux, laveurs et robots chez Electroplanet, Marjane Mall et Bricoma.",
    date="22 décembre 2026",
    read="5 min",
    body="""
<p class="lede">Ce relevé a été fait le 22 décembre 2026 sur les fiches publiques de trois revendeurs marocains. Il ne prétend pas être exhaustif : il donne des points de repère réels, avec l'enseigne et la date, pour situer un appareil avant de commander. Les prix barrés sont ceux affichés avant remise sur la même fiche.</p>

{prix_table}

<h2>Ce que disent ces chiffres</h2>
<p><strong>De 599 à 1 499 DH</strong>, on trouve des balais sans fil de marques courantes (Ufesa, Elexia, Arzum, Kenwood) avec 20 à 45 minutes d'autonomie annoncée. C'est le segment qui équipe la majorité des appartements, et les remises y sont fréquentes : plusieurs modèles relevés affichent 40 à 50 % de réduction le jour du relevé.</p>
<p><strong>De 399 à 1 099 DH</strong>, les traîneaux filaires couvrent le même budget avec plus de puissance et aucune limite de batterie. Un traîneau à 699 DH aspire plus fort qu'un balai à 1 499 DH, mais il faut tirer le cordon.</p>
<p><strong>De 3 499 à 5 999 DH</strong>, on entre dans les laveurs et les robots. Ce sont d'autres appareils, pas de meilleurs aspirateurs : ils lavent, ou ils travaillent seuls.</p>
<p><strong>Les marques se paient.</strong> Un balai Rowenta relevé à 1 599 DH était affiché à 2 589 DH, un Samsung à 5 199 DH au lieu de 5 699 DH. Le prix haut ne garantit pas plus d'aspiration : il achète surtout la filtration, le poids, le bruit et la disponibilité des pièces.</p>

<h2>Promotions : ce qu'il faut vérifier</h2>
<ul>
  <li>Vérifiez que la fiche affiche toujours le même prix au moment du paiement.</li>
  <li>Regardez le stock et le mode de retrait : certains revendeurs ne livrent pas dans toutes les villes.</li>
  <li>Demandez la facture : sans elle, pas de garantie.</li>
  <li>Méfiez-vous d'un prix barré très élevé : la remise affichée n'est intéressante que si le prix final est cohérent avec les autres enseignes.</li>
</ul>

<h2>Ce que le prix ne dit pas</h2>
<p>Deux aspirateurs au même prix peuvent différer sur trois points invisibles dans le tableau : la filtration (un filtre HEPA coûte plus cher à remplacer), la batterie (amovible ou non, et son prix de rechange), et la brosse (une brosse rotative avec des cheveux autour du rouleau demande un nettoyage régulier). Avant de payer, demandez le prix du filtre et celui de la batterie : c'est là que se joue le coût sur trois ans.</p>

<div class="note">
<strong>Comment lire ce tableau</strong>
Chaque ligne porte l'enseigne et la date du relevé. Un prix sans date ne vaut rien : sur ce rayon, les promotions changent d'une semaine à l'autre.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 3
PAGES.append(dict(
    slug="balai-ou-traineau.html",
    path="/guides/balai-ou-traineau.html",
    kicker="Décision",
    title="Aspirateur balai ou traîneau ? Comment trancher",
    h1="Aspirateur balai ou traîneau : la décision en trois cas",
    description="Faut-il acheter un balai sans fil ou un aspirateur traîneau filaire ? Les trois cas qui décident, le budget de chaque option et ce qu'on perd en choisissant l'un ou l'autre.",
    date="22 décembre 2026",
    read="7 min",
    body="""
<p class="lede">C'est la question qui revient dans tous les rayons, et la réponse dépend de deux choses seulement : la part de tapis dans votre logement, et la surface que vous voulez traiter d'une traite. Voici les trois cas, avec les prix relevés au Maroc.</p>

<h2>Cas 1 : carrelage, parquet, quelques tapis fins</h2>
<p>Vous aspirez souvent, peu longtemps, et vous voulez sortir l'appareil sans réfléchir. Le balai sans fil gagne : pas de cordon, léger, on le prend pour deux mètres carrés comme pour une pièce entière.</p>
<p>Budget : 599 à 1 499 DH pour un modèle courant, 1 599 à 2 499 DH pour une marque établie. Vérifiez le poids (moins de 3 kg) et l'autonomie en mode normal, pas en mode éco.</p>

<h2>Cas 2 : moquette, tapis épais, grande surface</h2>
<p>Là, c'est le traîneau filaire. Il arrache la poussière d'un tapis là où un balai se contente de passer dessus, il ne s'arrête pas au bout de vingt minutes, et son bac tient la maison entière.</p>
<p>Budget : 399 à 1 999 DH selon la filtration et la marque. Le compromis à accepter : le cordon et le bruit.</p>

<h2>Cas 3 : vous voulez les deux, sans payer deux fois</h2>
<p>La solution honnête en appartement : un balai sans fil d'abord, qui règle 80 % des passages, et un traîneau plus tard si un tapis ou une pièce le réclame. Dans l'autre sens, on achète un traîneau qu'on ne sort pas parce qu'il est trop long à installer, et la poussière s'installe.</p>
<p>Un balai à 799 DH et un traîneau à 699 DH font 1 498 DH : le prix d'un seul balai de marque, pour deux appareils qui se complètent.</p>

<h2>Ce qu'on perd dans chaque choix</h2>
<ul>
  <li><strong>Balai seul :</strong> la puissance sur tapis épais, et l'autonomie sur les grandes surfaces. Un balai meurt au milieu d'un salon de 40 m² en mode turbo.</li>
  <li><strong>Traîneau seul :</strong> la spontanéité. On ne sort pas un traîneau pour une miette, donc on le sort moins souvent.</li>
  <li><strong>Robot seul :</strong> les escaliers, les recoins, les voitures, et tout ce qui est en hauteur.</li>
</ul>

<h2>Ce que ça donne sur les sols d'ici</h2>
<p>Le carrelage et le marbre, très courants dans les appartements marocains, sont le terrain idéal d'un balai : la brosse ramasse la poussière fine sans la projeter, et le passage est rapide. Le zellige et les carreaux anciens à joints larges demandent en revanche une brosse souple, sinon les joints s'usent et la poussière s'accumule dans les creux.</p>
<p>Les tapis berbères et les tapis de salon épais sont l'inverse : ils retiennent le sable en profondeur, et un balai ne fait que passer dessus. C'est le cas typique où un traîneau filaire, avec sa brosse à tapis et sa puissance, fait un travail qu'aucun balai ne remplace. Si votre salon a un grand tapis, prévoyez les deux appareils, ou choisissez le traîneau et acceptez le cordon.</p>

<h2>Le calcul de l'autonomie, sans marketing</h2>
<p>Un balai annoncé à 45 minutes tient souvent 20 à 25 minutes en mode normal, et 8 à 12 minutes en mode turbo. Sur 80 m² de carrelage, un passage complet prend 10 à 15 minutes : un seul passage par charge suffit donc, mais pas deux. Si vous voulez nettoyer tout l'appartement d'affilée, regardez l'autonomie en mode normal, pas le chiffre en gros sur la boîte, et vérifiez si une deuxième batterie est fournie.</p>

<h2>Le piège de l'appareil « tout en un »</h2>
<p>Les balais vendus comme « aspirateur et laveur » lavent en effet, mais avec un réservoir minuscule et sans la puissance d'un vrai laveur. Les traîneaux vendus comme « silencieux » le sont en mode éco, celui qui n'aspire rien. Un appareil qui promet tout fait généralement chaque chose à moitié, et le prix le reflète mal.</p>

<div class="note">
<strong>Le calcul en une ligne</strong>
Un balai sans fil à 799 DH couvre le quotidien d'un appartement en carrelage. Si vous avez de la moquette ou un grand tapis, ajoutez un traîneau à 699 DH : au total moins de 1 500 DH, et chaque appareil reste dans son domaine.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 4
PAGES.append(dict(
    slug="entretien-aspirateur-filtres.html",
    path="/guides/entretien-aspirateur-filtres.html",
    kicker="Entretien",
    title="Entretien d'un aspirateur : filtres, brosse et batterie",
    h1="Entretien d'un aspirateur : ce qui le tue en premier",
    description="Comment entretenir un aspirateur au Maroc : laver ou remplacer le filtre, nettoyer la brosse, garder une batterie en vie, et reconnaître les pannes qui coûtent cher.",
    date="22 décembre 2026",
    read="8 min",
    body="""
<p class="lede">Un aspirateur ne meurt presque jamais de son moteur. Il meurt d'un filtre bouché, d'une brosse pleine de cheveux, ou d'une batterie laissée à plat pendant des mois. Trois gestes, faits au bon rythme, doublent la durée de vie d'un appareil à 800 DH.</p>

<h2>1. Le filtre, première cause de perte d'aspiration</h2>
<p>Un filtre encrassé réduit le débit d'air, le moteur chauffe, et l'aspiration s'effondre sans que rien ne soit cassé. Sur un appareil utilisé chaque semaine, nettoyez le filtre tous les mois.</p>
<ul>
  <li><strong>Filtre mousse ou nylon</strong> : se lave à l'eau tiède, sans savon agressif, et doit sécher complètement, 24 heures, avant d'être remis. Un filtre humide fait une odeur de moisi et abîme le moteur.</li>
  <li><strong>Filtre HEPA</strong> : se secoue, se brosse, et se remplace quand il est gris. Il ne se lave pas indéfiniment, et il coûte entre quelques dizaines et quelques centaines de dirhams selon le modèle.</li>
  <li><strong>Filtre de sortie</strong> : souvent oublié, il retient la poussière fine. S'il est noir, l'appareil recrache de la poussière dans la pièce.</li>
</ul>

<h2>2. La brosse et le rouleau</h2>
<p>Les cheveux s'enroulent autour du rouleau et finissent par le bloquer. Sur un balai, cela se sent tout de suite : la brosse tourne lentement, l'appareil saute, et l'autonomie chute. Coupez les cheveux au cutter le long du rouleau, tous les mois ou toutes les deux semaines si vous avez un animal.</p>
<p>Vérifiez aussi la petite roue et les brosses latérales d'un robot : un cheveu enroulé sur une roue suffit à le faire tourner en rond.</p>

<h2>3. Le bac et le sac</h2>
<p>Un bac plein à moitié perd déjà de l'aspiration. Videz-le après chaque usage plutôt qu'au moment où il déborde. Pour un modèle à sac, changez le sac quand il est aux trois quarts, pas quand il est plein : un sac tendu bloque l'air.</p>
<p>Lavez le bac à l'eau tiède de temps en temps, et séchez-le avant de le remettre. C'est aussi ce qui supprime l'odeur de poussière qui revient à chaque démarrage.</p>

<h2>4. La batterie</h2>
<p>Sur un balai sans fil, la batterie est la première pièce qui coûte cher. Trois règles :</p>
<ul>
  <li>Ne la laissez pas à zéro pendant des semaines. Une batterie lithium stockée vide se décharge profondément et perd sa capacité.</li>
  <li>Ne la chargez pas non plus en permanence sur le chargeur pendant des mois si l'appareil n'est pas utilisé.</li>
  <li>Rangez l'appareil à température ambiante, pas dans un placard chaud ni dehors.</li>
</ul>
<p>Une batterie qui tient cinq minutes au lieu de trente se remplace. Vérifiez son prix avant d'acheter l'appareil : c'est ce qui décide du coût réel sur trois ans.</p>

<h2>5. Les pannes qui coûtent cher</h2>
<ul>
  <li><strong>Plus d'aspiration, moteur qui tourne :</strong> filtre bouché, tuyau obstrué, bac plein. Dans 90 % des cas, rien n'est cassé.</li>
  <li><strong>Le moteur s'arrête au bout de quelques minutes :</strong> souvent une protection thermique déclenchée par un filtre encrassé. Laissez refroidir, nettoyez, réessayez.</li>
  <li><strong>La brosse ne tourne plus :</strong> cheveux enroulés, ou courroie usée sur un traîneau.</li>
  <li><strong>Odeur de brûlé :</strong> arrêtez tout de suite. Le moteur ou le cordon est en cause.</li>
</ul>

<h2>6. Ce qu'il faut garder à la maison</h2>
<p>Un filtre de rechange, un sac si l'appareil en utilise, et un cutter pour la brosse. Ce sont les seules pièces qui s'usent vraiment. Si le modèle que vous convoitez n'a ni filtre ni batterie disponibles au Maroc, c'est le vrai critère d'achat, avant la puissance.</p>

<div class="note">
<strong>Le test en une minute</strong>
Passez la main devant la brosse : si l'aspiration est faible alors que le moteur tourne normalement, le filtre ou le tuyau est bouché. Nettoyez avant de penser à racheter un appareil.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 5
PAGES.append(dict(
    slug="acheter-aspirateur-maroc.html",
    path="/guides/acheter-aspirateur-maroc.html",
    kicker="Acheter",
    title="Acheter un aspirateur au Maroc : garantie, pièces, service",
    h1="Acheter un aspirateur au Maroc : la liste avant de payer",
    description="Garantie, service après-vente, filtres et batteries disponibles au Maroc : ce qu'il faut vérifier avant d'acheter un aspirateur, et comment ne pas payer une marque pour rien.",
    date="22 décembre 2026",
    read="7 min",
    body="""
<p class="lede">Au Maroc, le prix affiché n'est pas le seul critère : ce qui décide vraiment du coût sur trois ans, c'est la disponibilité des filtres, des sacs et des batteries, et l'existence d'un service après-vente près de chez vous. Voici la liste à passer en revue avant de payer.</p>

<h2>1. Le modèle est-il vraiment vendu ici ?</h2>
<p>Beaucoup de références vues en ligne ne sont pas distribuées au Maroc. Elles arrivent par importation, sans pièces détachées. Avant d'acheter, vérifiez que le même modèle figure chez au moins deux revendeurs marocains : c'est le signe qu'un importateur le suit.</p>

<h2>2. Les consommables</h2>
<ul>
  <li><strong>Filtre</strong> : demandez son prix et sa disponibilité. Un filtre introuvable transforme un aspirateur en objet inutile en un an.</li>
  <li><strong>Sacs</strong> (si l'appareil en utilise) : vérifiez qu'ils se trouvent en grande surface ou chez le revendeur.</li>
  <li><strong>Batterie</strong> : pour un balai, demandez le prix de la batterie de rechange avant d'acheter. C'est souvent le tiers du prix de l'appareil.</li>
  <li><strong>Brosse</strong> : une brosse rotative se remplace, une brosse fixe non.</li>
</ul>

<h2>3. La garantie et le service</h2>
<p>Demandez où se fait la réparation, pas seulement combien de temps dure la garantie. Une garantie de deux ans qui exige d'envoyer l'appareil à Casablanca n'a pas la même valeur qu'un service dans votre ville. Vérifiez aussi que la facture porte le numéro de série.</p>

<h2>4. Le bruit et le poids, à essayer en magasin</h2>
<p>Deux chiffres que les fiches produit embellissent. Un balai de plus de 3 kg fatigue en hauteur ; un aspirateur au-dessus de 80 dB vous fera hésiter à le sortir le soir. Si vous achetez en magasin, demandez à le prendre en main, même éteint.</p>

<h2>5. La tension et la prise</h2>
<p>Le Maroc est en 220 V, avec des prises européennes. Un appareil importé d'un autre marché peut venir avec une fiche différente ou un chargeur 110 V : vérifiez la plaque avant de payer, et méfiez-vous des adaptateurs bon marché sur un appareil qui chauffe.</p>

<h2>6. Les promotions</h2>
<p>Sur ce rayon, les remises de 20 à 50 % sont courantes et parfois réelles : plusieurs modèles relevés le 22 décembre 2026 affichaient une réduction de 40 à 56 %. Deux règles : comparez le prix final, pas le pourcentage ; et vérifiez que le modèle n'est pas une fin de série dont les filtres ne seront plus produits.</p>

<h2>7. Le bon moment pour acheter</h2>
<p>Sur ce rayon, les promotions tournent : plusieurs modèles relevés le 22 décembre 2026 affichaient 40 à 56 % de remise, ce qui veut dire que le prix « normal » est rarement payé. Deux périodes sont intéressantes : les changements de gamme, quand un modèle est remplacé et que les derniers exemplaires baissent, et les opérations de fin d'année. Dans les deux cas, vérifiez que les filtres et la batterie du modèle restent disponibles : une fin de série à moitié prix coûte cher si le filtre ne se trouve plus.</p>

<h2>8. Livraison ou retrait</h2>
<p>Un aspirateur est volumineux et parfois lourd. Si le revendeur propose le retrait en magasin, cela évite les frais de livraison et permet de vérifier le carton avant de partir. Si vous commandez en ligne, vérifiez le délai et le transporteur : un appareil livré sans protection arrive souvent avec un bac fendu, et le remplacement prend des semaines.</p>

<h2>9. La liste courte</h2>
<ol>
  <li>Le modèle est-il vendu chez au moins deux revendeurs marocains ?</li>
  <li>Le filtre se trouve-t-il, et à quel prix ?</li>
  <li>La batterie est-elle amovible, et à quel prix ?</li>
  <li>Où se fait la réparation, et sous quelle garantie ?</li>
  <li>Le poids et le bruit sont-ils acceptables pour votre logement ?</li>
  <li>Le prix affiché est-il celui du jour, avec facture ?</li>
</ol>

<div class="note">
<strong>Notre règle</strong>
Nous ne citons que des prix vus sur des fiches de revendeurs marocains, avec la date. Si un modèle n'est plus vendu, la date vous dit de quand datait l'information.
</div>
"""))

# ---------------------------------------------------------------- À PROPOS
PAGES.append(dict(
    slug="a-propos.html",
    path="/a-propos.html",
    kicker="À propos",
    title="À propos d'Aspirateur Maroc",
    h1="À propos d'Aspirateur Maroc",
    description="Qui publie Aspirateur Maroc, comment les prix sont relevés, et pourquoi aucun commerçant ne paie pour figurer dans nos pages.",
    date="22 décembre 2026",
    read="2 min",
    meta=False,
    body="""
<p class="lede">Aspirateur Maroc est un site indépendant publié par TMBTP Studio, au Maroc. Il explique comment choisir et entretenir un aspirateur, avec des prix relevés en dirhams et datés.</p>

<h2>Pourquoi ce site</h2>
<p>Les fiches produit des revendeurs marocains donnent la puissance et le prix. Elles ne disent pas si un balai sans fil tient un appartement de 80 m², ni où trouver un filtre HEPA à Casablanca. Ces pages répondent à ces questions, dans l'ordre où elles se posent : choisir, comparer les prix, entretenir, acheter.</p>

<h2>Comment les prix sont relevés</h2>
<ul>
  <li>Chaque prix vient d'une page publique de revendeur marocain, lue à la date indiquée sur la ligne.</li>
  <li>Nous ne publions pas de prix estimé, ni de fourchette sans source.</li>
  <li>Les remises affichées par un revendeur sont reprises telles quelles, avec le prix barré d'origine.</li>
  <li>Un prix peut changer le lendemain : la date du relevé est là pour que vous sachiez de quand date l'information.</li>
</ul>

<h2>Indépendance</h2>
<p>Aucun commerçant ne paie pour figurer dans nos pages, et aucun classement n'est vendu. Les liens sortants renvoient vers les fiches des revendeurs dont nous citons les prix. Aujourd'hui, aucune commission ne nous est versée sur ces liens ; si cela change, la mention sera mise à jour sur chaque page concernée, et le pied de page le dira clairement.</p>

<h2>Corrections</h2>
<p>Si un prix, un modèle ou une information technique est faux ou périmé, écrivez-nous : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>. Nous corrigeons et nous indiquons la date de la correction.</p>
"""))

# ---------------------------------------------------------------- CONTACT
PAGES.append(dict(
    slug="contact.html",
    path="/contact.html",
    kicker="Contact",
    title="Contacter Aspirateur Maroc",
    h1="Contacter Aspirateur Maroc",
    description="Écrire à la rédaction d'Aspirateur Maroc : questions sur un guide, correction d'un prix, suggestion de sujet.",
    date="22 décembre 2026",
    read="1 min",
    meta=False,
    body="""
<p class="lede">Une seule adresse pour tout : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<h2>Ce à quoi nous répondons</h2>
<ul>
  <li>Une erreur de prix ou une fiche qui a changé.</li>
  <li>Une question sur un guide, un modèle cité, une méthode d'entretien.</li>
  <li>Une suggestion de sujet à traiter.</li>
</ul>

<h2>Ce que nous ne faisons pas</h2>
<ul>
  <li>Nous ne vendons pas d'aspirateurs et nous ne prenons pas de commandes.</li>
  <li>Nous ne réparons pas d'appareils : adressez-vous au revendeur ou au fabricant.</li>
  <li>Nous ne donnons pas de conseil sur une installation électrique : pour cela, un professionnel sur place.</li>
</ul>

<p class="small">Délai de réponse habituel : quelques jours ouvrés.</p>
"""))

# ---------------------------------------------------------------- CONFIDENTIALITÉ
PAGES.append(dict(
    slug="confidentialite.html",
    path="/confidentialite.html",
    kicker="Confidentialité",
    title="Confidentialité et cookies — Aspirateur Maroc",
    h1="Confidentialité et cookies",
    description="Quelles données ce site collecte, quels cookies il utilise, ce qu'il en est de la publicité et des liens vers les revendeurs.",
    date="22 décembre 2026",
    read="3 min",
    meta=False,
    body="""
<p class="lede">Ce site est un site de contenu statique. Il n'a pas de compte utilisateur, pas de formulaire, pas de newsletter, et il ne vous demande aucune donnée personnelle pour être lu.</p>

<h2>Qui est responsable</h2>
<p>Le site aspirateur.tmbtpstudio.com est publié par TMBTP Studio. Pour toute question relative à ces données : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<h2>Données techniques</h2>
<p>Le site est hébergé par GitHub Pages. Comme tout hébergeur, celui-ci reçoit les requêtes nécessaires à l'affichage des pages (adresse IP, type de navigateur, page demandée) et les conserve selon sa propre politique de confidentialité. Nous n'avons pas accès à ces journaux pour identifier des visiteurs.</p>

<h2>Cookies</h2>
<p>Aujourd'hui, ce site ne pose pas de cookie publicitaire ni de cookie de mesure d'audience, et n'utilise pas d'outil d'analyse tiers. Si cela change, cette page sera mise à jour avant la mise en service, avec la liste des cookies et la façon de les refuser.</p>

<h2>Publicité</h2>
<p>Ce site n'affiche pas de publicité à ce jour. S'il en affiche à l'avenir, ce sera très probablement via Google AdSense, et voici ce qu'il faudra savoir :</p>
<ul>
  <li>Google et ses partenaires utilisent des cookies pour diffuser des annonces en fonction de vos visites antérieures sur ce site ou sur d'autres sites.</li>
  <li>La publicité personnalisée peut être désactivée dans les <a href="https://www.google.com/settings/ads" rel="nofollow noopener" target="_blank">paramètres des annonces Google</a>.</li>
  <li>Vous pouvez aussi gérer les cookies des annonceurs partenaires via <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a>.</li>
</ul>

<h2>Liens vers les revendeurs</h2>
<p>Nos pages citent des prix relevés sur des sites de revendeurs marocains et renvoient vers leurs fiches. Une fois sur ces sites, ce sont leurs politiques de confidentialité et leurs cookies qui s'appliquent. Nous n'avons aucun accès aux données que vous y saisissez.</p>

<h2>Affiliation</h2>
<p>Aujourd'hui, aucun lien de ce site ne nous verse de commission. Si un programme d'affiliation est mis en place, les pages concernées le mentionneront explicitement, et le pied de page aussi. Cette mention ne changera pas nos relevés de prix : un modèle n'entre pas dans un guide parce qu'il rapporte.</p>

<h2>Vos droits</h2>
<p>Nous ne détenons pas de fichier de visiteurs. Pour toute demande liée à des données qui nous auraient été transmises par courriel, écrivez à <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<p class="small">Dernière mise à jour : 22 décembre 2026.</p>
"""))
