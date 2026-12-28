# Makes the current draft the live site: bash render.sh, look at draft/, then bash publish.sh, then commit and push.
cd "$(dirname "$0")"; mkdir -p docs/img
cp draft/{index,what-we-do,who-we-are,contact}.html draft/favicon.svg draft/logo.png draft/logo-mark.png docs/
cp draft/img/{aisle,audio,tools,forklift}.jpg docs/img/
