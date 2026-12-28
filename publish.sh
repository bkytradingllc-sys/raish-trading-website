# Makes the current draft the live site: bash render.sh, look at draft/, then bash publish.sh, then commit and push.
cd "$(dirname "$0")"; mkdir -p docs/img
cp draft/{index,what-we-do,who-we-are,contact}.html draft/favicon.svg draft/logo.png draft/logo-mark.png docs/
cp draft/img/{aisle,audio,tools,forklift}.jpg docs/img/
# Clean addresses on the live site: raishtrading.com/contact instead of /contact.html (the draft keeps .html so it opens from disk).
sed -i -E 's#(href="|content="|https://raishtrading\.com/)index\.html#\1/#g; s#https://raishtrading\.com//#https://raishtrading.com/#g; s#href="(what-we-do|who-we-are|contact)\.html#href="/\1#g; s#(https://raishtrading\.com/(what-we-do|who-we-are|contact))\.html#\1#g' docs/{index,what-we-do,who-we-are,contact}.html
# Repairs browsers that remembered the short www redirect of 2026-12-28 (see docs/refresh.js).
sed -i 's#</body>#<script src="/refresh.js"></script></body>#' docs/{index,what-we-do,who-we-are,contact}.html
