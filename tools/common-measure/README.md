# Common Measure build tools

The tools that build one issue of Common Measure: a web edition at site/common-measure-<mon>-<yyyy>.html and an email HTML file for Brevo.

## Setup in a fresh session
    git clone https://github.com/inparker-2027/parkeradvisory-site /home/claude/parkeradvisory-site
    cd /home/claude/parkeradvisory-site && git fetch origin newsletter-tools && git checkout origin/newsletter-tools -- tools/common-measure
    mkdir -p /home/claude/charts /home/claude/fonts
    cp tools/common-measure/*.py /home/claude/charts/ && cp tools/common-measure/fonts/*.ttf /home/claude/fonts/
    pip install --break-system-packages matplotlib pillow playwright
    git checkout -- . ; git status   # leave main clean

## Files
- content.py holds all of an issue's text, captions, dates and the SOURCES dictionary. Citations are [key]; each key maps to (full Chicago note, short form). The December 2026 sample issue is the model.
- build.py numbers notes in order of first use and writes the web page (from the header and footer of site/insights.html) and the email HTML. For a new issue, change WEB_URL, the page filename, the output email filename (Parker_CommonMeasure_<DDMonYYYY>.html), the date and the read time.
- make_charts.py builds static charts, share cards and the animated chart into site/assets/img/cm/. Prefix new chart files with cm-<mon><yyyy>-.
- shot.py renders the pages with Chrome at /usr/bin/google-chrome to check them.
- STYLE.md is the house style. Read it before writing.

## Sending
- Brevo: create a new draft campaign. Sender id 2 (ian@parkeradvisory.org), reply-to ian@parkeradvisory.org, recipients list #2 only. Pass the HTML as sha256:<hash>:<path>. Send a test to inparker@gmail.com only.
- Never send a campaign to a list, and never merge to main. Open a pull request for the web edition; Ian reviews and merges.
