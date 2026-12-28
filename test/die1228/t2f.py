def yes(g):
    return g.evaluate("()=>{const b=[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&!b.classList.contains('vgback')&&/^(종료하고 나가기|나가기|종료|종료하기|.*칠판으로 나가기|네.*|예)$/.test(b.innerText.trim()))[0];if(b){const t=b.innerText;b.click();return t}return 0}")
