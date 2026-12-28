// On 2026-12-28 this site briefly redirected to www, and browsers that visited then remembered it.
// Reloading each address once replaces that stale memory with the real page. Safe to delete after 2027.
try{if(localStorage.getItem("rt-refresh")!=="1")Promise.all(["/","/index.html","/what-we-do.html","/who-we-are.html","/contact.html","/what-we-do","/who-we-are","/contact"].map(function(p){return fetch(p,{cache:"reload"})})).then(function(){localStorage.setItem("rt-refresh","1")}).catch(function(){})}catch(e){}
