// Shared "New game" button: same look in every game, asks first only if a game is unfinished.
(()=>{
const btn=document.getElementById('new');if(!btn)return;
btn.textContent='New game';
btn.style.cssText='display:block;margin:60px auto 30px;font:14px -apple-system,system-ui,sans-serif;opacity:.7;background:none;color:#eef3ee;border:1px solid #fff6;border-radius:8px;padding:8px 12px';

// Sit just under "How to play", well away from the game controls. Without it, go to the bottom.
const help=document.querySelector('details');
if(help){
 help.style.marginTop='70px';
 btn.style.marginTop='16px';
 help.after(btn);
}else document.body.append(btn);

const finished=()=>{
 const win=document.getElementById('win'),msg=document.getElementById('msg');
 return (win&&getComputedStyle(win).display!='none')||
  /wins|won|Draw|Stalemate|Solved|Cracked|Out of guesses|No moves|Boom/.test(msg?msg.textContent:'');
};

const box=document.createElement('div');
box.style.cssText='position:fixed;inset:0;z-index:60;background:#000c;display:none;place-content:center;gap:24px;padding:24px;text-align:center';
const b='font:17px -apple-system,system-ui,sans-serif;border:1px solid #fff6;border-radius:8px;padding:12px 18px;';
box.innerHTML=`<b style="color:#fff">Are you sure? This game will be lost.</b><button style="${b}background:#eef3ee;color:#16181d">Keep playing</button><button style="${b}background:none;color:#fff">Yes, start a new game</button>`;
document.body.append(box);
const [,keep,go]=box.children;

// Some games have their own prompt: confirm it automatically so only this one is seen.
btn.addEventListener('click',()=>{if(document.getElementById('sure'))document.getElementById('yes').click()});

let ok=false;
addEventListener('click',e=>{
 if(e.target!==btn||ok||finished())return;
 e.stopPropagation();box.style.display='grid';
},true);
keep.onclick=()=>box.style.display='none';
go.onclick=()=>{box.style.display='none';ok=true;btn.click();ok=false;scrollTo(0,0)};
})();