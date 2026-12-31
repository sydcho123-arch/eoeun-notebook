const T='{to|in order to|so as to}';
module.exports=[
{lv:'쉬움',k:'내 꿈은 유명한 요리사가 되는 것이다.',h:['dream','become','famous chef'],a:['My dream is to {become|be} a famous chef.','To {become|be} a famous chef is my dream.','It is my dream to {become|be} a famous chef.'],
 no:['My dream is become a famous chef.','My dream is to become famous chef.','My dream was to become a famous chef.','My dream is becoming a famous chef.']},
{lv:'쉬움',k:'Minsu는 그의 낡은 가방을 고치기로 결정했다.',h:['decide','fix','old bag'],a:['Minsu {decided|chose} to {fix|repair|mend} his old bag.','Minsu made a decision to {fix|repair|mend} his old bag.'],
 no:['Minsu decide to fix his old bag.','Minsu decided fixing his old bag.','Minsu decided to fixed his old bag.','Minsu decided to fix old bag.']},
{lv:'보통',k:'나는 어제 읽을 책 세 권을 샀다.',h:['buy','read'],a:['I bought {three|3} books to read yesterday.','Yesterday, I bought {three|3} books to read.'],
 no:['I buy three books to read yesterday.','I bought three book to read yesterday.','I bought three books read yesterday.','I bought to read three books yesterday.','I yesterday bought three books to read.']},
{lv:'보통',k:'Peter는 그 행복한 순간들을 담기 위해 드론들을 사용할 것이다.',h:['capture','happy moments','drones'],a:['Peter {will|is going to} use {the|} drones '+T+' capture {the|those} happy moments.','{To|In order to|So as to} capture {the|those} happy moments, Peter {will|is going to} use {the|} drones.'],
 no:['Peter will uses drones to capture the happy moments.','Peter use drones to capture the happy moments.','Peter will use drones to captures the happy moments.','Peter will use drones for capture the happy moments.']},
{lv:'보통',k:'그녀는 그녀의 오랜 친구들을 다시 만나서 매우 기뻤다.',h:['happy','meet','old friends'],a:['She was {very|so|really} {happy|glad|pleased|delighted} to {meet|see} her old friends {again|once again|once more}.'],
 no:['She is very happy to meet her old friends again.','She was very happy to met her old friends again.','She was very happy meet her old friends again.','She was happy to meet her old friends again.']},
{lv:'보통',k:'우리는 뜨거운 마실 것이 필요하지 않다.',h:['need','hot','drink'],a:['We do not need {anything|something} hot to drink.','We need nothing hot to drink.'],
 no:["We don't need hot something to drink.","We don't need something to drink hot.","We didn't need anything hot to drink.","We don't need anything hot drink."]},
{lv:'보통',k:'그는 가지고 놀 장난감이 없다.',h:['toy','play'],a:['He does not have {a toy|toys|any toys|any toy} to play with.','He has {no toys|no toy} to play with.','He has not got {a toy|toys|any toys|any toy} to play with.','There are no toys for him to play with.','There is no toy for him to play with.','He has {no toys|no toy} with which to play.','He does not have {a toy|toys|any toys} with which to play.'],
 no:["He doesn't have a toy to play.","He don't have a toy to play with.","He doesn't has toys to play with.","He doesn't have toy to play with."]},
{lv:'어려움',k:'나의 할머니는 90살까지 사셨고, 그녀의 꿈은 세계를 여행하는 것이었다.',h:['live','travel the world'],a:['My {grandmother|grandma} lived to be 90 {years old|}, and her dream was to travel {around|all around|all over|across|} the world.','My {grandmother|grandma} lived to be 90 {years old|}, and to travel {around|all over|} the world was her dream.'],
 no:['My grandmother live to be 90, and her dream was to travel the world.','My grandmother lived to be 90, and her dream is to travel the world.','My grandmother lived be 90, and her dream was to travel the world.','My grandmother lived to be 90, and her dream was travel the world.']},
{lv:'어려움',k:'Goldilocks는 더 많은 ‘좋아요’를 받기 위해 웃긴 사진들을 올리기로 결정했다.',h:['post','funny pictures','likes'],a:['Goldilocks decided to post {some|} funny {pictures|photos} '+T+' {get|receive|have|gain} more likes.','{To|In order to|So as to} {get|receive|have|gain} more likes, Goldilocks decided to post {some|} funny {pictures|photos}.'],
 no:['Goldilocks decided to post funny pictures to got more likes.','Goldilocks decide to post funny pictures to get more likes.','Goldilocks decided post funny pictures to get more likes.','Goldilocks decided to post funny pictures to get many likes.']},
{lv:'어려움',k:'나는 배가 고팠기 때문에 먹을 것을 사기 위해 그 가게에 갔다.',h:['hungry','buy','store'],
 a:(()=>{const F='{something|some food|food} to eat',B='{get|buy}',W='I went to the {store|shop}',C='{because|since|as} I was hungry';return[
  `${C}, ${W} ${T} ${B} ${F}.`,`${W} ${T} ${B} ${F} ${C}.`,`${C}, ${T} ${B} ${F}, ${W}.`,`${T} ${B} ${F}, ${W} ${C}.`,`I was hungry, so ${W} ${T} ${B} ${F}.`]})(),
 no:['Because I am hungry, I went to the store to buy something to eat.','Because I was hungry, I go to the store to buy something to eat.','Because I was hungry, I went to the store buy something to eat.','Because I was hungry, I went to the store to buy eat something.']}];
