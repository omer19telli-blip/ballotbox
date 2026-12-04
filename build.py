#!/usr/bin/env python3
"""Builds the Ballot Box Games website (static HTML) from the data below.
Run:  python3 build.py      then publish the folder (GitHub Pages).
To add a game or a Google Play link, edit GAMES and run it again."""
import os, html

EMAIL = 'ballotboxgames@gmail.com'
BASE = '/ballotbox/'   # site address path; becomes '/' once the site moves to its own domain
UPDATED = '4 December 2026'
CUR = ' aria-current="page"'
OPT = ' class="opt"'
HERE = os.path.dirname(os.path.abspath(__file__))

APPLE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9 0 0-2.7-1-2.7-4.1zM13.9 5c.7-.9 1.2-2.1 1.1-3.3-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.2 1.1.1 2.3-.6 3-1.5z"/></svg>'
PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 2.6v18.8c0 .4.5.7.9.5l16.2-9.4c.4-.2.4-.8 0-1L4.9 2.1c-.4-.2-.9.1-.9.5z"/></svg>'

# order = order on the home page
GAMES = [
  dict(slug='democracy-simulator', img='democracy', name='Democracy Simulator', short='Democracy Simulator',
       tag='Run one of 19 real nations. Pass laws through parliament, balance the budget and win the next election.',
       devices='iPhone · iPad', appstore='https://apps.apple.com/app/id6761004116',
       play=None, play_soon=True,   # set play='https://play.google.com/store/apps/details?id=com.democracysim.app' when live
       support='democracy-simulator/', privacy='democracy-simulator/privacy/'),
  dict(slug='front-page', img='frontpage', name='Front Page: Editor Simulator', short='Front Page',
       tag='Edit the last independent newspaper in a country sliding into dictatorship. Tonight, you decide the front page.',
       devices='iPhone · iPad', appstore='https://apps.apple.com/app/id6841677694',
       support='https://omer19telli-blip.github.io/frontpage/', privacy='https://omer19telli-blip.github.io/frontpage/privacy/'),
  dict(slug='coup', img='coup', name='Coup: Dictator Simulator', short='Coup',
       tag='You just seized power in a small, fictional country. Swipe to rule, build your nation and try to keep your chair.',
       devices='iPhone', appstore='https://apps.apple.com/app/id6841665811',
       support='https://omer19telli-blip.github.io/coup/', privacy='https://omer19telli-blip.github.io/coup/privacy/'),
  dict(slug='diplomat', img='diplomat', name='Diplomat: Council Simulator', short='Diplomat',
       tag='Lobby 14 ambassadors, write the text clause by clause and get your resolution through the Security Council.',
       devices='iPhone', appstore='https://apps.apple.com/app/id6841686835',
       support='https://omer19telli-blip.github.io/diplomat/', privacy='https://omer19telli-blip.github.io/diplomat/privacy/'),
  dict(slug='home-end', img='homeend', name='Home End: Soccer Club Owner', short='Home End',
       tag='Inherit a football club. The manager picks the team; the wages, the ground, the sponsors and the bank are yours.',
       devices='iPhone', appstore='https://apps.apple.com/app/id6832538308',
       support='home-end/', privacy='home-end/privacy/'),
  dict(slug='pixel-earth', img='pixelearth', name='Pixel Earth: God Simulator', short='Pixel Earth',
       tag='A sandbox god game on a spinning pixel planet. Place a few people and watch villages become empires.',
       devices='iPhone · iPad', appstore='https://apps.apple.com/app/id6827429400',
       support='pixel-earth/', privacy='pixel-earth/privacy/'),
]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800;900&family=Schibsted+Grotesk:wght@400;600;800&display=swap" rel="stylesheet">')

MARK = ('<svg class="mark" viewBox="0 0 40 40" aria-hidden="true">'
        '<rect x="9" y="2" width="22" height="17" rx="2" fill="#f3ecdc" transform="rotate(-6 20 10)"/>'
        '<path d="M14 9l3 3 6-6" stroke="#e2453c" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round" transform="rotate(-6 20 10)"/>'
        '<rect x="3" y="16" width="34" height="22" rx="4" fill="#f2c14e"/><rect x="11" y="19" width="18" height="3.5" rx="1.75" fill="#16133a"/>'
        '<rect x="3" y="27" width="34" height="3" fill="#e2453c"/></svg>')

def page(title, desc, body, root, current=''):
    nav = [('', 'Games', 'games'), ('#contact' if current == 'home' else root + '#contact', 'Contact', 'contact'), (root + 'privacy/', 'Privacy', 'privacy')]
    navh = ''.join(f'<a href="{(root + "#games") if k == "games" else h}"{CUR if current == k else ""}{OPT if k == "games" else ""}>{t}</a>' for h, t, k in nav)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="website">
<meta name="theme-color" content="#16133a">
{FONTS}<link rel="stylesheet" href="{root}site.css"><link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
</head><body>
<header class="top"><div class="wrap"><a class="brand" href="{root}">{MARK}<span class="name">Ballot Box Games</span></a><nav aria-label="Main">{navh}</nav></div></header>
<main>
{body}
</main>
<footer><div class="wrap"><span>© 2026 Ballot Box Games · Small strategy games for iPhone and iPad</span><span><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{root}privacy/">Privacy</a></span></div></footer>
</body></html>
'''

def link(g, key, root):
    u = g[key]
    return u if u.startswith('http') else root + u

def store_buttons(g, root):
    b = f'<a class="btn" href="{g["appstore"]}">{APPLE_SVG}App Store</a>'
    if g.get('play'):
        b += f' <a class="btn" href="{g["play"]}">{PLAY_SVG}Google Play</a>'
    elif g.get('play_soon'):
        b += f' <span class="btn soon">{PLAY_SVG}Google Play soon</span>'
    return b

def home():
    cards = []
    for g in GAMES:
        cards.append(f'''<article class="card" id="{g["slug"]}">
  <div class="shot"><img src="img/{g["img"]}-shot1.jpg" alt="{html.escape(g["short"])} screenshot" loading="lazy" width="600" height="1304"><span class="free">Free to start</span></div>
  <div class="body">
    <div class="head"><img src="img/{g["img"]}-icon.jpg" alt="" width="52" height="52"><h3>{html.escape(g["short"])}<small>{html.escape(g["name"])} · {g["devices"]}</small></h3></div>
    <p>{html.escape(g["tag"])}</p>
    <div class="links">{store_buttons(g, "")}</div>
    <div class="small-links"><a href="{link(g, "support", "")}">Support</a><a href="{link(g, "privacy", "")}">Privacy</a></div>
  </div>
</article>''')
    ballot = ('<svg class="ballot" viewBox="0 0 250 300" aria-hidden="true"><rect x="20" y="10" width="210" height="270" rx="6" fill="#f3ecdc"/>'
              '<rect x="45" y="40" width="160" height="16" rx="3" fill="#16133a"/>'
              + ''.join(f'<rect x="45" y="{90+i*52}" width="26" height="26" rx="3" fill="none" stroke="#16133a" stroke-width="4"/><rect x="88" y="{98+i*52}" width="{110-i*14}" height="10" rx="5" fill="#cfc4ab"/>' for i in range(4))
              + '<path d="M48 145l10 10 18-24" stroke="#e2453c" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    body = f'''<section class="hero"><div class="wrap">
{ballot}
<h1>Small games about <em>big decisions.</em></h1>
<p>Strategy and simulation games for iPhone and iPad. Run a country, a newspaper, a football club or a whole planet, and live with what you choose.</p>
<ul class="facts"><li>Free to start</li><li>No ads</li><li>No subscriptions</li><li>Plays offline</li></ul>
</div></section>
<div class="wrap">
<h2 class="sec" id="games">Our games</h2>
<div class="games">
{chr(10).join(cards)}
</div>
<section class="contact" id="contact"><div><h2>Say hello</h2><p>Questions, bugs, ideas or press: we read every message.</p></div><a class="btn" href="mailto:{EMAIL}">{EMAIL}</a></section>
</div>'''
    return page('Ballot Box Games: strategy and simulation games for iPhone',
                'Ballot Box Games makes small strategy and simulation games for iPhone and iPad: Democracy Simulator, Front Page, Coup, Diplomat, Home End and Pixel Earth.',
                body, '', 'home')

def app_page(g, title, inner, root, is_privacy):
    tabs = (f'<nav class="tabs" aria-label="{html.escape(g["short"])} pages"><a href="{root}{g["support"]}"{"" if is_privacy else CUR}>Support</a>'
            f'<a href="{root}{g["privacy"]}"{CUR if is_privacy else ""}>Privacy</a></nav>')
    head = (f'<div class="apphead"><img src="{root}img/{g["img"]}-icon.jpg" alt="" width="72" height="72"><div><h1>{html.escape(g["short"])}</h1>'
            f'<p class="sub">{html.escape(g["name"])} · {g["devices"]}</p></div></div>')
    body = f'<div class="wrap narrow page">{head}{tabs}\n{inner}\n<h2>Contact</h2><p>Questions, bugs or ideas: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>\n<p>{store_buttons(g, root)}</p></div>'
    return page(f'{g["name"]}: {title}', f'{g["name"]} {title.lower()}: help, purchases, saves and contact.', body, root)

def qa(items):
    return '\n'.join(f'<div class="q"><b>{q}</b><p>{a}</p></div>' for q, a in items)

def shots(g, root):
    return '<div class="shots">' + ''.join(f'<img src="{root}img/{g["img"]}-shot{i}.jpg" alt="{html.escape(g["short"])} screenshot {i}" loading="lazy">' for i in (1, 2, 3)) + '</div>'

PRIV_COMMON = '''<h2>Data we collect</h2>
<p><b>None.</b> The game does not collect, store on a server or share any personal data. There are no accounts, no analytics, no advertising and no tracking. We have no servers.</p>
<h2>What stays on your device</h2>
<p>{local} It is never sent to us. Deleting the app deletes it.</p>
<h2>Purchases</h2>
<p>{purchases} Payments are handled by {stores}. The game only learns whether you own an item; it never sees your payment details.</p>
<h2>Feedback and ratings</h2>
<p>{feedback}</p>
<h2>Children</h2>
<p>The game does not knowingly collect any data from anyone, including children.</p>
<h2>Changes</h2>
<p>If this policy changes, this page will be updated and the date below will change.</p>
<p class="updated">Last updated: {updated}</p>'''

def build():
    out = {}
    out['index.html'] = home()
    g = {x['slug']: x for x in GAMES}

    # Democracy Simulator
    d = g['democracy-simulator']
    out['democracy-simulator/index.html'] = app_page(d, 'Support', f'''<p class="lead">Run one of 19 real nations, one decision at a time. Approve or reject the memos on your desk, set taxes and spending, pass laws through parliament and win the next election.</p>
{shots(d, "../")}
<h2>How to play</h2>
<ul>
<li>Memos land on your desk. Swipe right (or tap Approve) to approve, left to reject.</li>
<li>Open <b>Budget</b> to turn the five big dials: taxes, interest rate, spending, social and infrastructure.</li>
<li>Pass laws with political points (PP). Every law needs a majority in parliament.</li>
<li>Tap <b>Next</b> to move time. After 16 quarters, the voters decide.</li>
</ul>
<h2>Common questions</h2>
{qa([
 ('What is free?', 'The United States, Germany and Sweden are free to play. <b>Unlock All Countries</b> opens the other 16. <b>Dynasty &amp; Scenarios</b> adds every scenario, three crisis scenarios and Endless Career. Both are one-time purchases. Tips are optional and unlock nothing.'),
 ('My purchase is not unlocked', 'Open Settings (⚙️) and tap <b>Restore purchases</b>. Use the same Apple ID you bought with. Unlocks are never removed once the game has seen them.'),
 ('Where is my saved game?', 'The game saves by itself after every quarter, and Settings → Save &amp; load has extra slots. Saves are kept only on your device.'),
 ('Languages', 'English, Türkçe, Português (BR), Español and Français. Change it in Settings.'),
 ('Android?', 'An Android version for Google Play is coming soon.'),
 ('Ads, accounts, internet?', 'No ads, no account and no subscription. The game plays offline.'),
])}''', '../', False)
    out['democracy-simulator/privacy/index.html'] = app_page(d, 'Privacy policy', PRIV_COMMON.format(
        local='Your saves, settings and purchase status are stored on your device (in the app\'s storage and app settings). On Android, the system backup may include them in the backup your phone makes to your own Google account; we cannot access it.',
        purchases='Unlock All Countries and Dynasty &amp; Scenarios are optional one-time purchases; tips are optional and unlock nothing.',
        stores='Apple (App Store) on iPhone and iPad, and Google (Google Play) on Android',
        feedback='“Send feedback” in Settings opens your own e-mail app with a short pre-filled note (game version, language, and whether the full game is unlocked). Nothing is sent unless you send the e-mail; we use your address only to reply. The rating prompt is Apple\'s or Google Play\'s own window, and we receive nothing from it.',
        updated=UPDATED), '../../', True)

    # Home End
    h = g['home-end']
    out['home-end/index.html'] = app_page(h, 'Support', f'''<p class="lead">You have just inherited a football club. The manager picks the team; everything else is your job: the wages, the bank balance, the stands, the sponsors and the supporters.</p>
{shots(h, "../")}
<h2>Common questions</h2>
{qa([
 ('What is free?', 'Your first season is free. One optional purchase unlocks the full career, forever. No ads and no subscription.'),
 ('I bought Home End before it was free', 'You keep everything. If your seasons are still locked, open the unlock screen and tap <b>Restore Purchases</b>.'),
 ('My purchase is not unlocked', 'Tap <b>Restore Purchases</b> on the unlock screen, signed in with the same Apple ID you used to buy.'),
 ('Where are my saves?', 'Owner menu → Saves: three careers, an autosave plus three save points each. Export writes a file you can keep in Files; Import checks a file before replacing anything. If the app closes unexpectedly, the previous autosave is restored.'),
 ('Sound and tips', 'Owner menu → Settings for sound. Owner menu → Help → Replay the five tips.'),
 ('Internet?', 'Home End plays fully offline. All clubs, people and companies are fictional.'),
])}
<p>Requires iOS 18 or later.</p>''', '../', False)
    out['home-end/privacy/index.html'] = app_page(h, 'Privacy policy', PRIV_COMMON.format(
        local='Your careers, saves and settings are stored on your iPhone, and in any file you choose to export.',
        purchases='The full career is an optional one-time purchase.',
        stores='Apple (App Store)',
        feedback='The game does not send anything to us. If you e-mail us, we use your address only to reply.',
        updated=UPDATED), '../../', True)

    # Pixel Earth
    p = g['pixel-earth']
    out['pixel-earth/index.html'] = app_page(p, 'Support', f'''<p class="lead">A sandbox god game on a spinning pixel planet. Place a handful of people and watch them build villages, kingdoms and empires, from stone tools to rockets.</p>
{shots(p, "../")}
<h2>How to play</h2>
<ul>
<li>Pick a power from the tray and tap the planet: people, land, weather, blessings and disasters.</li>
<li>Spin and zoom the globe to follow your nations. The history book records what happens.</li>
<li>Follow the goals and the short first-time guide if you are not sure where to start.</li>
</ul>
<h2>Common questions</h2>
{qa([
 ('What is free?', 'The sandbox is free to play. One optional purchase, <b>Premium</b>, unlocks every power, forever.'),
 ('My purchase is not unlocked', 'Open the Premium screen and tap <b>Restore purchase</b>, signed in with the same Apple ID you used to buy.'),
 ('What is kept on my device?', 'Your goals and settings (such as sound and map mode) are kept on your device.'),
 ('Ads, accounts, internet?', 'No ads, no account and no subscription. Pixel Earth plays offline.'),
])}''', '../', False)
    out['pixel-earth/privacy/index.html'] = app_page(p, 'Privacy policy', PRIV_COMMON.format(
        local='Your goals, settings and purchase status are stored on your device.',
        purchases='Premium is an optional one-time purchase.',
        stores='Apple (App Store)',
        feedback='The game does not send anything to us. If you e-mail us, we use your address only to reply.',
        updated=UPDATED), '../../', True)

    # studio privacy
    rows = ''.join(f'<li><a href="{link(x, "privacy", "../")}">{html.escape(x["name"])}</a></li>' for x in GAMES)
    out['privacy/index.html'] = page('Privacy: Ballot Box Games', 'How Ballot Box Games handles your data: our games collect no personal data.', f'''<div class="wrap narrow page"><h1>Privacy</h1>
<p class="lead">Our games do not collect personal data. There are no accounts, no analytics, no advertising and no tracking, and we run no servers. Your games, saves and settings stay on your device.</p>
<h2>Purchases</h2><p>Optional purchases are handled by Apple (App Store) or Google (Google Play). We never see your payment details; the game only learns whether you own an item.</p>
<h2>E-mail</h2><p>If you write to us, we use your e-mail address and message only to reply, and we do not share them.</p>
<h2>Each game's privacy policy</h2><ul>{rows}</ul>
<h2>This website</h2><p>This site has no cookies, analytics or forms. It is hosted on GitHub Pages and loads fonts from Google Fonts; like any web host, they may log technical data such as your IP address.</p>
<h2>Contact</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p class="updated">Last updated: {UPDATED}</p></div>''', '../', 'privacy')

    out['404.html'] = page('Page not found: Ballot Box Games', 'Page not found.', '<div class="wrap narrow page"><h1>Not found</h1><p class="lead">This page does not exist. <a href="'+BASE+'">Back to our games</a>.</p></div>', BASE)

    for path, txt in out.items():
        full = os.path.join(HERE, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, 'w').write(txt)
    print('built', len(out), 'pages')

if __name__ == '__main__':
    build()
