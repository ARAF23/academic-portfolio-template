from pathlib import Path
from html import escape

out = Path(__file__).resolve().parent / 'dist'
out.mkdir(exist_ok=True)
NAME = 'Your Name'
INITIALS = 'YN'
github = '#social-1'
linkedin = '#social-2'
email = 'mailto:yourgmail@example.com'
menu = {'About':'index.html','Experience':'experience.html','Teaching':'teaching.html','Publications':'publications.html','Projects':'projects.html','Achievements':'achievements.html','Contact':'contact.html'}

def link(label, url, css=''):
    return f'<a class="{css}" href="{url}">{escape(label)}</a>'

profiles = (
    ('github', 'Social 1', github),
    ('linkedin', 'Social 2', linkedin),
    ('scholar', 'Social 3', '#social-3'),
    ('researchgate', 'Social 4', '#social-4'),
)

def brand_icon(name):
    return f'<img class="brand-icon" src="icons/{name}.svg" width="18" height="18" alt="">'

def branded_link(name, label, url, css='profile-link'):
    return f'<a class="{css}" href="{escape(url, quote=True)}">{brand_icon(name)}<span>{escape(label)}</span></a>'

def profile_links():
    return ''.join(branded_link(*profile) for profile in profiles)

def icon(name):
    paths = {
        'code': '<path d="m8 6-6 6 6 6m8-12 6 6-6 6m-3-15-2 18"/>',
        'award': '<circle cx="12" cy="9" r="6"/><path d="m8 14-2 8 6-3 6 3-2-8m-4-8 1 2 2 .3-1.5 1.5.4 2L12 11l-1.9 1 .4-2L9 8.3l2-.3z"/>',
        'paper': '<path d="M6 3h8l4 4v14H6zm8 0v5h4M9 12h6m-6 4h6"/>',
        'education': '<path d="m2 9 10-5 10 5-10 5zm4 2v6c3 3 9 3 12 0v-6m4-2v6"/>',
    }
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{paths[name]}</svg>'

def section(title, body):
    return f'<section class="wrap"><h2>{title}</h2>{body}</section>'

def item(title, desc, meta='', tags=(), action='', category=None, css='row'):
    attrs = f' data-category="{category}"' if category else ''
    chips = '<div class="tags">' + ''.join(f'<span>{escape(tag)}</span>' for tag in tags) + '</div>' if tags else ''
    return f'<article class="{css}"{attrs}><div class="meta">{escape(meta)}</div><h3>{escape(title)}</h3><p>{escape(desc)}</p>{chips}{action}</article>'

def filters(categories):
    return '<div class="filters" aria-label="Filter by category">' + ''.join(f'<button type="button" data-filter="{cat}" aria-pressed="{str(i == 0).lower()}">{cat}</button>' for i,cat in enumerate(('All', *categories))) + '</div>'

def page(name, intro, body):
    title = escape(NAME) if name == 'About' else name
    nav = ''.join(f'<a href="{file}"{" aria-current=page" if label == name else ""}>{label}</a>' for label,file in menu.items())
    cv_link = '<a class="cta secondary" href="your-resume.pdf" download>Download CV</a>' if (out / 'your-resume.pdf').exists() else '<span class="cta secondary">CV coming soon</span>'
    if name == 'About':
        hero = f'<section class="hero hero-home"><div class="wrap"><div><p class="eyebrow">Your field · Your interests · Your expertise</p><h1>{title}</h1><p class="intro">{intro}</p><p>Write a short introduction about yourself, your interests, and your professional goals.</p><div class="actions">{link("Explore projects", menu["Projects"], "cta")}{link("View publications", menu["Publications"], "cta secondary")}{cv_link}</div></div><div class="art" aria-hidden="true"></div></div></section>'
    elif name == 'Contact':
        hero = ''
    else:
        hero = f'<section class="hero"><div class="wrap"><h1>{title}</h1><p class="intro">{intro}</p></div></section>'
    (out / menu[name]).write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{escape(intro)}"><title>{title} | Research &amp; Portfolio</title><script src="theme.js"></script><link rel="stylesheet" href="style.css"><script src="site.js" defer></script></head>
<body><header><div class="wrap bar"><a class="brand" href="index.html"><span class="monogram" aria-hidden="true">{escape(INITIALS)}</span> {escape(NAME)}</a><button class="navtoggle" type="button" aria-expanded="false" aria-controls="navigation">Menu</button><nav id="navigation" aria-label="Main navigation">{nav}</nav><button class="theme-toggle" type="button" aria-label="Dark mode" aria-pressed="false" hidden><span aria-hidden="true">☾</span></button></div></header><main>{hero}{body}</main><footer><div class="wrap section-head"><span>{escape(NAME)}</span><div class="actions">{profile_links()}</div></div></footer></body></html>''', encoding='utf-8')

# Example entries only: replace these with your own information.
projects = [
    ('Your Project Title', 'Describe your project, its purpose, and results.', 'Software', ('Skill 1', 'Skill 2'), '#'),
    ('Another Project Title', 'Add another project description here.', 'Research', ('Skill 3',), '#'),
]
def project_card(project):
    title, desc, cat, tags, url = project
    return item(title, desc, cat, tags, link('View code', url, 'outline'), cat, 'card')
# Each publication needs a unique key, venue, year, type, authors, abstract and optional DOI URL.
papers = [dict(key='example-paper', title='Your Publication Title', venue='Your Conference Name', year='2026', type='Conference', authors=[NAME], summary='Replace this with your publication abstract.', doi='')]
def paper_card(paper):
    key = paper['key']
    doi = paper['doi']
    fields = dict(title=paper['title'], booktitle=paper['venue'], year=paper['year'])
    bib = '@' + ('article' if paper['type'] == 'Journal' else 'inproceedings') + '{' + key + ',\n  author={' + ' and '.join(paper['authors']) + '},\n  title={' + paper['title'] + '},\n  ' + ('journal' if paper['type'] == 'Journal' else 'booktitle') + '={' + paper['venue'] + '},\n  year={' + paper['year'] + '}\n}\n'
    (out / f'{key}.bib').write_text(bib, encoding='utf-8')
    authors = [f'<strong>{escape(author)}</strong>' if author.lower() == NAME.lower() else escape(author) for author in paper['authors']]
    venue, summary = paper['type'], paper['summary']
    return f'''<article class="paper-card" data-year="{fields['year']}" data-type="{escape(paper['type'])}">
      <div class="paper-mark"><span>{venue}</span>{icon('paper')}</div>
      <div class="paper-body"><h3>{escape(fields['title'])}</h3>
      <p class="authors">{', '.join(authors)}</p><p><cite>{escape(fields['booktitle'])}</cite> · {fields['year']}</p>
      <div class="actions"><button class="outline" data-panel="abs-{key}" aria-controls="abs-{key}" aria-expanded="false">ABS</button>
      {link('DOI', doi, 'outline') if doi else ''}
      <button class="outline" data-panel="bib-{key}" aria-controls="bib-{key}" aria-expanded="false">BIB</button></div>
      <div class="paper-panel" id="abs-{key}" hidden><span class="meta">Abstract summary</span><p>{escape(summary)}</p></div>
      <div class="paper-panel" id="bib-{key}" hidden><div class="actions"><a class="outline" href="{key}.bib" download>Download BibTeX</a><button class="outline" type="button" data-copy-bib>Copy BibTeX</button></div><span class="copy-status" role="status"></span><pre><code>{escape(bib)}</code></pre></div>
      </div></article>'''


publication_cards = ''.join(map(paper_card, papers))
courses = [('COURSE 101', 'Your Course Title', 'Describe the course and your teaching responsibilities.')]
stats = '<div class="stats"><div class="wrap">' + ''.join(f'<div><strong data-count="{n}">{n}</strong><span>{label}</span></div>' for n,label in [(len(papers),'Example publications'),(len(projects),'Example projects'),(len(courses),'Example courses')]) + '</div></div>'
featured = '<div class="grid">' + ''.join(map(project_card, projects)) + '</div>'
news = '<ul class="news"><li><time>Month Year</time><span>Add your latest news or milestone here.</span></li></ul>'
recognition = item('Your Award Title', 'Describe your achievement.', 'Award · Year')
page('About','Your professional title and short biography.', stats + section('News',news) + section('Selected publications',publication_cards) + section('Selected projects',featured) + section('Research recognition',recognition))
page('Projects','Showcase your work and personal projects.',section('Browse projects',filters(tuple(dict.fromkeys(p[2] for p in projects))) + f'<p role="status">{len(projects)} items</p>' + featured))
year_options = ''.join(f'<option>{escape(y)}</option>' for y in sorted({p['year'] for p in papers}, reverse=True))
type_options = ''.join(f'<option>{escape(t)}</option>' for t in sorted({p['type'] for p in papers}))
publication_filters = f'''<div class="publication-filters">
<label>Year<select id="publication-year"><option value="">All years</option>{year_options}</select></label>
<label>Publication type<select id="publication-type"><option value="">All types</option>{type_options}</select></label>
</div><p id="publication-count" role="status">{len(papers)} publications</p>'''
page('Publications','List your research publications here.',section('Browse publications', publication_filters + publication_cards))

def education_card(logo, period, location, degree, subject, school, description=''):
    return f'''<article class="education-card"><div class="education-side">
    <img src="{logo}" alt="" width="52" height="52"><span>{period}</span><span>{location}</span></div>
    <div><h3>{degree}</h3><p class="education-subject">{subject}</p><p>{school}</p>
    {f'<p>{description}</p>' if description else ''}</div></article>'''

def distinction(title, description, metadata, symbol='award', action=''):
    return f'''<article class="recognition distinction"><div class="award-mark">{icon(symbol)}</div>
    <div><h3>{title}</h3><p class="meta">{metadata}</p><p>{description}</p>{action}</div></article>'''


course_cards = '<div class="grid">' + ''.join(item(title, description, code, css='card') for code,title,description in courses) + '</div>'
page('Teaching','Describe your teaching interests and experience.', section('Teaching experience',item('Your Teaching Role','Describe your responsibilities.','Your Institution · Start – End')) + section('Courses assisted',course_cards))
page('Experience','Describe your professional and academic experience.',section('Work and research',item('Your Job Title','Describe your responsibilities and achievements.','Your Organization · Start – End')) + section('Education',education_card('icons/institution.svg','Start – End','Your Location','Your Degree','Your Field','Your University','Add your education details.')) + section('Technical skills',item('Your Skills','List your technical skills.',tags=('Skill 1','Skill 2','Skill 3'))))
page('Achievements','Showcase your awards and certifications.',section('Academic distinction',recognition) + section('Certifications',item('Your Certificate Title','Describe your certification.','Issuing Organization · Year')))
contact_intro = 'Get in touch about opportunities, collaborations, or questions.'
contact = f'''<section class="wrap contact-section">
<h1>Contact</h1>
<div class="contact-layout">
<div class="contact-info"><p>{contact_intro}</p>
<dl><dt>Email</dt><dd>{link(email.removeprefix('mailto:'), email)}</dd></dl>
<div class="actions">{profile_links()}</div></div>
<form class="contact-form" data-recipient="{escape(email, quote=True)}">
<label for="contact-name">Name</label>
<input id="contact-name" name="name" autocomplete="name" placeholder="Your name" required maxlength="120">
<label for="contact-email">Email</label>
<input id="contact-email" name="email" type="email" autocomplete="email" placeholder="you@example.com" required maxlength="254">
<label for="contact-message">Message</label>
<textarea id="contact-message" name="message" rows="6" placeholder="Your message" required maxlength="2000"></textarea>
<button class="contact-send" type="submit" disabled>Open email draft</button>
<p class="contact-note">Opens your email app with the message ready to send.</p>
</form></div></section>'''
page('Contact', contact_intro, contact)
