from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER

# ── Couleurs ───────────────────────────────────────────────
GOLD      = colors.HexColor('#c9a04a')
DARK      = colors.HexColor('#1a1a18')
DARK2     = colors.HexColor('#2e2e2b')
CREAM     = colors.HexColor('#f5f0e8')
MUTED     = colors.HexColor('#888884')
WHITE     = colors.white
BG_LIGHT  = colors.HexColor('#fdf9f2')
BG_DARK   = colors.HexColor('#1a1a18')

# ── Document ────────────────────────────────────────────────
doc = SimpleDocTemplate(
    "/Users/tibo/Desktop/visibilité locale/guide-vscode-github-netlify.pdf",
    pagesize=A4,
    leftMargin=2*cm, rightMargin=2*cm,
    topMargin=2.2*cm, bottomMargin=2*cm,
    title="Guide VS Code + GitHub + Netlify",
    author="Visibilité Locale"
)

W = A4[0] - 4*cm  # largeur utile

# ── Styles ──────────────────────────────────────────────────
styles = getSampleStyleSheet()

def S(name, **kw):
    return ParagraphStyle(name, **kw)

sTitle = S('sTitle',
    fontName='Helvetica-Bold', fontSize=22,
    textColor=WHITE, leading=28, spaceAfter=4,
    alignment=TA_CENTER)

sSubTitle = S('sSubTitle',
    fontName='Helvetica', fontSize=11,
    textColor=colors.HexColor('#ccccbb'), leading=16,
    alignment=TA_CENTER)

sTag = S('sTag',
    fontName='Helvetica-Bold', fontSize=7,
    textColor=GOLD, leading=10, spaceAfter=6,
    spaceBefore=18, letterSpacing=1.5)

sSectionTitle = S('sSectionTitle',
    fontName='Helvetica-Bold', fontSize=13,
    textColor=DARK, leading=18, spaceAfter=6, spaceBefore=4)

sStepTitle = S('sStepTitle',
    fontName='Helvetica-Bold', fontSize=10.5,
    textColor=DARK, leading=15, spaceAfter=3)

sBody = S('sBody',
    fontName='Helvetica', fontSize=9.5,
    textColor=colors.HexColor('#444442'), leading=15,
    spaceAfter=5)

sTip = S('sTip',
    fontName='Helvetica-Oblique', fontSize=9,
    textColor=colors.HexColor('#666660'), leading=14)

sCode = S('sCode',
    fontName='Courier-Bold', fontSize=9,
    textColor=DARK, leading=14,
    leftIndent=8, backColor=colors.HexColor('#f2efe8'))

sNote = S('sNote',
    fontName='Helvetica', fontSize=8.5,
    textColor=MUTED, leading=13)

sFooter = S('sFooter',
    fontName='Helvetica', fontSize=8,
    textColor=MUTED, alignment=TA_CENTER)

# ── Helpers ─────────────────────────────────────────────────
def gold_bar():
    return HRFlowable(width='100%', thickness=3, color=GOLD, spaceAfter=14, spaceBefore=6)

def thin_line():
    return HRFlowable(width='100%', thickness=0.5, color=colors.HexColor('#e8e4dc'),
                      spaceAfter=10, spaceBefore=10)

def step_block(num, title, lines, tip=None):
    """Retourne un bloc étape avec numéro, titre, contenu et astuce optionnelle."""
    num_para = Paragraph(f"<b>{num}</b>", ParagraphStyle('num',
        fontName='Helvetica-Bold', fontSize=10, textColor=WHITE,
        alignment=TA_CENTER, leading=14))

    content = [Paragraph(title, sStepTitle)]
    for line in lines:
        content.append(Paragraph(line, sBody))
    if tip:
        content.append(Spacer(1, 4))
        content.append(Paragraph(f"<i>💡 {tip}</i>", sTip))

    data = [[num_para, content]]
    t = Table(data, colWidths=[0.9*cm, W - 0.9*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND',  (0,0), (0,0), GOLD),
        ('VALIGN',      (0,0), (-1,-1), 'TOP'),
        ('ALIGN',       (0,0), (0,0), 'CENTER'),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING',(0,0), (-1,-1), 6),
        ('TOPPADDING',  (0,0), (-1,-1), 8),
        ('BOTTOMPADDING',(0,0),(-1,-1), 8),
        ('ROWBACKGROUNDS', (1,0),(1,0), [colors.HexColor('#fafaf7')]),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#e8e4dc')),
    ]))
    return KeepTogether([t, Spacer(1, 6)])

def info_row(label, value):
    data = [[
        Paragraph(f"<b>{label}</b>", ParagraphStyle('lbl', fontName='Helvetica-Bold',
            fontSize=9, textColor=DARK, leading=13)),
        Paragraph(value, ParagraphStyle('val', fontName='Helvetica',
            fontSize=9, textColor=colors.HexColor('#444'), leading=13))
    ]]
    t = Table(data, colWidths=[3.5*cm, W - 3.5*cm])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LINEBELOW', (0,0), (-1,-1), 0.4, colors.HexColor('#eeead8')),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
    ]))
    return t

# ── Header banner ────────────────────────────────────────────
def header_banner():
    data = [[
        Paragraph("VS Code + GitHub + Netlify", sTitle),
        Paragraph("Mettre à jour votre site en une commande", sSubTitle),
    ]]
    t = Table([[
        Paragraph("VS Code + GitHub + Netlify", sTitle),
    ]], colWidths=[W])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_DARK),
        ('TOPPADDING', (0,0), (-1,-1), 22),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 20),
        ('RIGHTPADDING', (0,0), (-1,-1), 20),
    ]))

    t2 = Table([[
        Paragraph("Déploiement continu — Guide de mise en place", sSubTitle),
    ]], colWidths=[W])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_DARK),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 22),
        ('LEFTPADDING', (0,0), (-1,-1), 20),
        ('RIGHTPADDING', (0,0), (-1,-1), 20),
    ]))

    gold = Table([['']], colWidths=[W], rowHeights=[4])
    gold.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1), GOLD)]))

    return [t, t2, gold]

# ── Récap visuel en haut ──────────────────────────────────────
def workflow_table():
    items = [
        ["VS Code", "Tu modifies\nle fichier"],
        ["→", ""],
        ["GitHub", "Tu envoies\nla modif"],
        ["→", ""],
        ["Netlify", "Site mis à jour\nautomatiquement"],
    ]
    cells = []
    for label, sub in items:
        if label == "→":
            cells.append(Paragraph("<b>→</b>", ParagraphStyle('arr',
                fontName='Helvetica-Bold', fontSize=16, textColor=GOLD,
                alignment=TA_CENTER, leading=20)))
        else:
            inner = Table([[
                Paragraph(f"<b>{label}</b>", ParagraphStyle('wl',
                    fontName='Helvetica-Bold', fontSize=9.5, textColor=WHITE,
                    alignment=TA_CENTER, leading=13)),
            ],[
                Paragraph(sub, ParagraphStyle('ws',
                    fontName='Helvetica', fontSize=8, textColor=colors.HexColor('#ccccbb'),
                    alignment=TA_CENTER, leading=11)),
            ]], colWidths=[2.8*cm])
            inner.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), DARK2),
                ('TOPPADDING', (0,0), (-1,-1), 8),
                ('BOTTOMPADDING', (0,0), (-1,-1), 8),
                ('LEFTPADDING', (0,0), (-1,-1), 6),
                ('RIGHTPADDING', (0,0), (-1,-1), 6),
            ]))
            cells.append(inner)

    col_widths = [2.9*cm, 1.2*cm, 2.9*cm, 1.2*cm, 3.2*cm]
    t = Table([cells], colWidths=col_widths)
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 2),
        ('RIGHTPADDING', (0,0), (-1,-1), 2),
    ]))

    wrapper = Table([[t]], colWidths=[W])
    wrapper.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), DARK),
        ('TOPPADDING', (0,0), (-1,-1), 16),
        ('BOTTOMPADDING', (0,0), (-1,-1), 16),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    return wrapper

# ── Recap coûts ──────────────────────────────────────────────
def recap_table():
    rows = [
        ["Outil", "Coût", "Rôle"],
        ["VS Code", "Gratuit", "Éditeur de code"],
        ["Git / Git Bash", "Gratuit", "Synchronisation avec GitHub"],
        ["GitHub", "Gratuit", "Stockage du code en ligne"],
        ["Netlify", "Gratuit", "Hébergement du site"],
    ]
    col_w = [3.5*cm, 2.5*cm, W - 6*cm]
    t = Table(rows, colWidths=col_w)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DARK),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('TEXTCOLOR', (0,1), (-1,-1), colors.HexColor('#333')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#fafaf7'), WHITE]),
        ('GRID', (0,0), (-1,-1), 0.4, colors.HexColor('#e0dbd0')),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('ALIGN', (1,0), (1,-1), 'CENTER'),
        ('TEXTCOLOR', (1,1), (1,-1), colors.HexColor('#2a7a2a')),
        ('FONTNAME', (1,1), (1,-1), 'Helvetica-Bold'),
    ]))
    return t

# ── Build content ────────────────────────────────────────────
story = []

# Header
story += header_banner()
story.append(Spacer(1, 14))

# Intro
story.append(Paragraph("PRINCIPE", sTag))
story.append(workflow_table())
story.append(Spacer(1, 16))

story.append(Paragraph(
    "Une fois la mise en place effectuée (environ 30 min), chaque modification de ton site "
    "sera en ligne en <b>moins de 30 secondes</b> avec une seule commande.",
    sBody))

story.append(thin_line())

# ── PARTIE 1 : Installation ──────────────────────────────────
story.append(Paragraph("PARTIE 1 — INSTALLATION (une seule fois)", sTag))
story.append(Paragraph("Ce que tu dois installer sur ton ordinateur", sSectionTitle))
story.append(Spacer(1, 6))

story.append(step_block("1", "Installer VS Code",
    ["Va sur <b>code.visualstudio.com</b> et télécharge la version macOS.",
     "Installe l'application comme n'importe quelle app Mac (glisse dans Applications)."],
    tip="C'est l'éditeur de code le plus utilisé au monde, gratuit et en français."))

story.append(step_block("2", "Installer Git",
    ["Ouvre le Terminal (CMD + Espace → tape 'Terminal').",
     "Tape la commande : <b>git --version</b>",
     "Si Git n'est pas installé, macOS te proposera automatiquement de l'installer. Accepte."],
    tip="Git est l'outil qui va envoyer tes fichiers sur GitHub."))

story.append(step_block("3", "Créer un compte GitHub",
    ["Va sur <b>github.com</b> et crée un compte gratuit.",
     "Choisis un nom d'utilisateur professionnel (ex. visibilite-locale)."],
    tip="GitHub est le coffre-fort en ligne où ton code est stocké."))

story.append(step_block("4", "Connecter Git à ton compte GitHub",
    ["Dans le Terminal, tape ces 2 commandes (remplace avec ton vrai nom et email) :",
     "<b>git config --global user.name \"Ton Nom\"</b>",
     "<b>git config --global user.email \"ton@email.com\"</b>"],
    tip="À faire une seule fois sur ton Mac."))

story.append(thin_line())

# ── PARTIE 2 : Premier projet ────────────────────────────────
story.append(Paragraph("PARTIE 2 — METTRE UN SITE SUR GITHUB", sTag))
story.append(Paragraph("À faire une fois par nouveau client", sSectionTitle))
story.append(Spacer(1, 6))

story.append(step_block("5", "Créer un dépôt GitHub pour le client",
    ["Sur <b>github.com</b>, clique sur le bouton vert <b>'New'</b>.",
     "Nomme le dépôt (ex. brasserie-muret), laisse-le en Public, clique <b>'Create repository'</b>."],
    tip="Un dépôt (repository) = le dossier en ligne du site de ton client."))

story.append(step_block("6", "Ouvrir le dossier du site dans VS Code",
    ["Ouvre VS Code → Fichier → Ouvrir le dossier → sélectionne le dossier du site.",
     "Tu vois le fichier index.html dans la barre latérale gauche."],))

story.append(step_block("7", "Envoyer le site sur GitHub",
    ["Dans VS Code, ouvre le Terminal intégré : <b>Terminal → Nouveau terminal</b>.",
     "Tape ces commandes une par une (les instructions exactes sont sur la page GitHub) :",
     "<b>git init</b>",
     "<b>git add .</b>",
     "<b>git commit -m \"premier envoi\"</b>",
     "<b>git branch -M main</b>",
     "<b>git remote add origin https://github.com/tonpseudo/brasserie-muret.git</b>",
     "<b>git push -u origin main</b>"],
    tip="Ces commandes ne sont à taper qu'une seule fois. Ensuite, une seule suffira."))

story.append(thin_line())

# ── PARTIE 3 : Netlify ───────────────────────────────────────
story.append(Paragraph("PARTIE 3 — CONNECTER NETLIFY À GITHUB", sTag))
story.append(Paragraph("Le site se met à jour automatiquement", sSectionTitle))
story.append(Spacer(1, 6))

story.append(step_block("8", "Importer depuis GitHub sur Netlify",
    ["Connecte-toi sur <b>netlify.com</b>.",
     "Clique sur <b>'Add new site'</b> → <b>'Import an existing project'</b> → <b>'GitHub'</b>.",
     "Autorise Netlify à accéder à GitHub, puis sélectionne le dépôt du client."],))

story.append(step_block("9", "Configurer et déployer",
    ["Laisse tous les paramètres par défaut.",
     "Clique sur <b>'Deploy site'</b>.",
     "Netlify met le site en ligne en moins d'une minute avec une URL temporaire."],
    tip="C'est la dernière fois que tu utilises Netlify manuellement pour ce client."))

story.append(step_block("10", "Connecter le nom de domaine du client",
    ["Dans Netlify → ton site → <b>Domain settings</b> → <b>Add custom domain</b>.",
     "Entre le domaine du client (ex. brasserie-muret.fr) et suis les instructions DNS.",
     "Le site est accessible sous le vrai domaine en moins de 24h."],))

story.append(thin_line())

# ── PARTIE 4 : Utilisation quotidienne ───────────────────────
story.append(Paragraph("PARTIE 4 — UTILISATION AU QUOTIDIEN", sTag))
story.append(Paragraph("Modifier le site d'un client en 3 étapes", sSectionTitle))
story.append(Spacer(1, 6))

daily = [
    ["1", "Modifie le fichier", "Ouvre le dossier du client dans VS Code. Fais ta modification dans index.html. Sauvegarde (CMD+S)."],
    ["2", "Envoie sur GitHub", "Dans le terminal VS Code :\ngit add .\ngit commit -m \"description de la modif\"\ngit push"],
    ["3", "C'est en ligne", "Netlify détecte automatiquement le push GitHub et met le site à jour en moins de 30 secondes."],
]

for num, title, desc in daily:
    story.append(step_block(num, title, [desc]))

story.append(Spacer(1, 4))

# Astuce importante
tip_data = [[
    Paragraph("⚡", ParagraphStyle('icon', fontSize=18, leading=20, alignment=TA_CENTER)),
    [
        Paragraph("<b>Astuce : l'extension GitHub de VS Code</b>", ParagraphStyle('th',
            fontName='Helvetica-Bold', fontSize=9.5, textColor=DARK, leading=14)),
        Paragraph(
            "Installe l'extension <b>'GitHub Pull Requests'</b> dans VS Code "
            "(icône Extensions à gauche → cherche GitHub). "
            "Tu pourras envoyer tes modifs en cliquant sur un bouton, "
            "sans jamais taper de commande dans le terminal.",
            sBody)
    ]
]]
tip_t = Table(tip_data, colWidths=[1.2*cm, W - 1.2*cm])
tip_t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#fdf9f2')),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('LEFTPADDING', (0,0), (-1,-1), 10),
    ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ('TOPPADDING', (0,0), (-1,-1), 10),
    ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ('LINEAFTER', (0,0), (0,-1), 3, GOLD),
    ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#e8e4dc')),
]))
story.append(tip_t)
story.append(Spacer(1, 14))

story.append(thin_line())

# ── Récap outils ─────────────────────────────────────────────
story.append(Paragraph("RÉCAPITULATIF DES OUTILS", sTag))
story.append(recap_table())
story.append(Spacer(1, 16))

# ── Footer ────────────────────────────────────────────────────
story.append(HRFlowable(width='100%', thickness=2, color=GOLD, spaceAfter=10))
story.append(Paragraph(
    "Ce guide t'a été remis avec la livraison de ton site web.  ·  Des questions ? Contacte ton prestataire.",
    sFooter))

# ── Génération ───────────────────────────────────────────────
doc.build(story)
print("✅ PDF généré : guide-vscode-github-netlify.pdf")
