# Rule check: bulk.jsonl (es/pt/zh questions matched to rules via an English back-translation, `prompt_en`)

Adaption evaluation: score before 6.0, after 5.9, improvement -1.7%

| Lang | Rows | With a rule | Agree (after) | Agree (seed before) | Unclassified |
|---|---|---|---|---|---|
| en | 300 | 266 | 88% | – | 1 |
| es | 300 | 251 | 87% | – | 17 |
| pt | 300 | 245 | 83% | – | 11 |
| zh | 300 | 254 | 87% | – | 9 |

Publish filter: kept 1062 of 1200 rows (agree with their rule or have none); dropped 138 rule mismatches.

## Spot check (10 random rows per language; mark wrong answers by hand)

### en
- **expected recycling / answered recycling**: Quick question: I have an aluminum foil tray from a takeout meal that's still got some sauce residue on it. How do I toss this? → Stream: Blue recycling cart
Reason: Clean aluminum foil and foil trays are accepted in Boston's recycling program.
Prep: Wipe off the sauce residue thoroughly and ball the tray up before placing it in the cart.
- **expected recycling / answered recycling**: We used a lot of aluminum foil for grilling and it's got charred food bits on it; do I rinse this off or throw it away? → Stream: Blue recycling cart
Reason: Clean aluminum foil is accepted in Boston's recycling, but foil with charred food residue must be cleaned first.
Preparation: Wipe off the charred food bits and ball the foil up before
- **expected None / answered zero_waste_day**: I'm cleaning out my garage and found some car-related materials and old batteries. If I miss the May Zero Waste Day, are there other dates or locations in Bosto → Zero Waste Day
Car-related materials and batteries are accepted at scheduled Zero Waste Day events in Boston.
If you miss the May 16 event, plan to attend one of the upcoming dates on June 27, August 15, or September 26 
- **expected recycling / answered recycling**: I have an aluminum foil sheet that's been used for roasting veggies; it's got some oil on it. How do I prep this for disposal? → **Stream:** Blue recycling cart
**Reason:** Clean aluminum foil is accepted in Boston's recycling program.
**Prep:** Wipe off the oil and food residue, then ball the foil up before placing it in the cart.
- **expected recycling / answered recycling**: I've got some aluminum foil that's been balled up but still has some sauce on it; is this acceptable for the blue cart? → Stream: Blue recycling cart
Reason: Boston accepts clean aluminum foil in the recycling, but foil with food residue like sauce is not considered clean and can contaminate the batch.
Preparation: Wipe off all the sauce un
- **expected recycling / answered recycling**: I have a pizza box that's mostly clean but has one crust left in it, where does it go? → Blue recycling cart. Boston's food waste bins don't take pizza boxes; they are considered recycling. Prep: take out leftover food and crusts (those go in a food waste bin).
- **expected recycling / answered recycling**: Some aluminum foil I used to cover leftovers is crumpled up and has a bit of cheese stuck to it. Do I need to wash it perfectly or just wipe it down before recy → Blue recycling cart: Clean foil is accepted, so you just need to wipe off the food residue rather than washing it perfectly. Prep: wipe off the cheese and ball the foil up before placing it in the cart.
- **expected recycling / answered recycling**: I have a bunch of old junk mail and some envelopes with those plastic windows, can these go in the blue bin? → **Stream:** Blue recycling cart
**Reason:** Boston accepts newspaper, junk mail, magazines, office paper, and envelopes even if they have plastic windows or staples.
**Preparation:** Keep the paper clean and dry before p
- **expected recycling / answered recycling**: I have a paper bag that got a little wet from rain but is now dry, along with some clean newspaper. Are these okay for the blue bin? → Blue recycling cart. Clean, dry paper bags and newspaper are accepted even if the bag was previously wet, as long as it is now dry. Prep: Ensure both items are completely dry and free of any food residue before placing t
- **expected recycling / answered trash**: This cardboard box is wet from the rain and has some food stains on the inside; can it still go in the recycling bin? → trash. Wet and food-stained cardboard does not meet the clean and dry requirement for recycling. Prep: Flatten the box and place it in your regular trash bin.

### es
- **expected recycling / answered recycling**: Tengo una bolsa de papel de supermercado que tiene algunas manchas de grasa en el fondo por llevar comida para llevar. ¿Esto va al contenedor de residuos alimen → Contenedor azul de reciclaje. Las bolsas de papel se aceptan en el reciclaje incluso con manchas menores de grasa, mientras que los contenedores de residuos alimenticios son para restos orgánicos. Preparación: asegúrese 
- **expected recycling / answered recycling**: Tengo una mezcla de correo no deseado, una caja de pizza grasosa y algo de aluminio limpio; ¿cómo clasifico este lote mixto de residuos domésticos? → - **Correo no deseado**: Contenedor azul de reciclaje. El papel se acepta incluso con ventanas de sobre. Preparación: Manténgalo limpio y seco antes de colocarlo en el contenedor.
- **Caja de pizza grasosa**: Contenedor 
- **expected recycling / answered recycling**: Tengo un sobre con una ventana de plástico y una grapa metálica que lo mantiene cerrado. ¿Necesito quitarlos antes de reciclarlo? → Contenedor azul de reciclaje. Las grapas y las ventanas de los sobres se aceptan en el reciclaje de Boston sin necesidad de quitarlas. Preparación: mantenga el sobre limpio y seco antes de colocarlo en su contenedor azul
- **expected recycling / answered recycling**: Hola, tengo una caja de pizza grasosa con algunas sobras de corteza aún adentro. ¿Dónde va esto en Boston? → Coloque la caja vacía en el contenedor azul de reciclaje, ya que los contenedores de residuos alimenticios de Boston no aceptan cajas de pizza. Solo asegúrese de sacar primero la comida sobrante y las corteza y colocarla
- **expected recycling / answered recycling**: Tengo algo de papel viejo de oficina con grapas y una bandeja de aluminio que ha sido limpiada; ¿dónde van estos? → **Flujo:** Contenedor azul de reciclaje
**Motivo:** Boston acepta papel limpio con grapas y bandejas de aluminio limpias de residuos de comida en su reciclaje de flujo único.
**Preparación:** Asegúrese de que el papel es
- **expected recycling / answered recycling**: Tengo una pila de papel de oficina con algo de encuadernación espiral de cuaderno aún adherida a algunas hojas. ¿Necesito arrancar los espirales metálicos antes → Flujo: Contenedor azul de reciclaje
Razón: Boston acepta papel mixto, incluyendo papel de oficina y cuadernos, y los pequeños componentes metálicos como las encuadernaciones espirales no necesitan ser retirados.
Preparac
- **expected recycling / answered recycling**: Hola, tengo una caja de pizza grasosa con algunas sobras de masa pegadas en el fondo. ¿Dónde va eso en Boston? → Coloque la caja de pizza en su contenedor azul de reciclaje. Los contenedores de residuos alimenticios de Boston no aceptan cajas de pizza; estas se consideran reciclables. Preparación: retire los restos de comida y las 
- **expected recycling / answered recycling**: Tengo una caja de envío que está limpia, pero tiene unas bridas de plástico alrededor, ¿va en el contenedor azul? → Contenedor azul de reciclaje. Se acepta cartón limpio y seco. Preparación: retire las bridas de plástico, vacíela (sin poliestireno expandido ni plástico en su interior) y aplánela; el cartón adicional va junto al conten
- **expected recycling / answered recycling**: Acabo de mudarme y tengo un montón de cajas de Amazon aplastadas, pero una todavía tiene algunos cacahuetes de embalaje de poliestireno expandido (Styrofoam) de → Contenedor azul de reciclaje
El cartón limpio y seco se acepta para reciclaje, pero el poliestireno expandido (Styrofoam) está prohibido y debe retirarse.
Preparación: Vacíe todos los cacahuetes de embalaje de poliestire
- **expected recycling / answered recycling**: Tengo algunas cajas de Amazon vacías. ¿Simplemente las tiro al contenedor azul tal como están? → Flujo: Contenedor azul de reciclaje
Razón: Las cajas de cartón limpias y secas, como las de Amazon, se aceptan en el programa de reciclaje de Boston.
Preparación: Vacíe cualquier material de embalaje restante (como polie

### pt
- **expected donate / answered donate**: Temos uma sacola enorme de casacos de inverno e botas limpos e secos que as crianças não usam mais. Ouvi dizer que têxteis não podem mais ser descartados no lix → Descarte ou doação de roupas: Casacos de inverno e botas limpos e secos são proibidos no lixo e devem ser doados ou coletados como têxteis. Preparação: Coloque os itens em uma sacola bem amarrada e agende uma coleta de t
- **expected None / answered recycling**: Esta bandeja de alumínio tem alguns resíduos de comida queimados; preciso esfregá-la para limpar ou basta jogá-la no lixo? → Caçamba de reciclagem azul. Alumínio limpo é aceito. Preparo: remova qualquer resíduo de comida e amasse-o formando uma bola.
- **expected recycling / answered food_waste**: Olá, tenho esta caixa de pizza engordurada com algumas cascas sobrando dentro do jantar de ontem à noite. Onde isso vai em Boston? → Isso vai no contentor azul de reciclagem. Os contentores de resíduos alimentares de Boston não aceitam caixas de pizza; elas contam como reciclagem. Preparação: retire as sobras de comida e as cascas (estas vão para um c
- **expected recycling / answered recycling**: Tenho uma caixa de envio que tem algumas inserções de espuma dentro, posso colocar a coisa toda na lixeira azul? → Contentor de reciclagem azul. Papelão limpo e seco é aceito, mas as inserções de espuma devem ser removidas. Preparação: esvazie-a (sem isopor ou plástico dentro) e achate-a.
- **expected recycling / answered recycling**: Tenho um pouco de papel-alumínio com muitos resíduos de comida e uma pilha de jornais secos; para onde devo descartá-los em Boston? → **Papel-alumínio com muitos resíduos de comida**: Este item não pertence ao contentor de reciclagem azul, pois Boston aceita apenas papel-alumínio limpo; você deve remover todos os resíduos pesados de comida e limpá-lo a
- **expected None / answered None**: Tenho cerca de dez caixas de declarações de imposto de renda antigas e documentos pessoais com grampos e clipes de papel ainda neles que preciso triturar. Bosto → Dia do Resíduo Zero
Boston oferece trituração de papel no local para até 10 caixas de documentos nestes eventos, permite que grampos e clipes de papel permaneçam, mas não permite que os residentes observem o processo de 
- **expected recycling / answered recycling**: Tenho uma pilha de envelopes com janelas e alguns catálogos antigos; preciso remover as janelas de plástico antes de reciclar? → Fluxo: Carrinho de reciclagem azul
Motivo: Boston aceita papel, revistas e envelopes com janelas como estão, portanto, grampos e janelas de plástico não precisam ser removidos.
Preparação: Mantenha os envelopes e catálog
- **expected recycling / answered recycling**: Olá, tenho uma caixa de pizza engordurada com algumas bordas sobrando dentro. Onde isso vai em Boston? → Coloque a caixa de pizza no seu contentor azul de reciclagem. Os contentores de resíduos alimentares de Boston não aceitam caixas de pizza; elas contam como reciclagem. Basta retirar primeiro a comida sobrada e as bordas
- **expected recycling / answered recycling**: Tenho alguma correspondência publicitária que inclui um cartão de resposta com uma tira plástica destacável. Preciso remover a tira plástica antes de colocar o  → **Fluxo:** Contentor de reciclagem azul
**Motivo:** Boston aceita papel misto, como correspondência publicitária e cartões de resposta, na reciclagem, mesmo que tenham pequenos componentes plásticos, como envelopes com j
- **expected recycling / answered recycling**: Tenho um pouco de papel-alumínio que foi amassado com restos de comida e algumas revistas limpas; como devo separá-los corretamente? → **Fluxo:** Carrinho de reciclagem azul
**Motivo:** Papel-alumínio limpo e revistas são materiais aceitos no programa de reciclagem de fluxo único de Boston.
**Preparação:** Limpe todos os resíduos de comida do papel-alum

### zh
- **expected None / answered zero_waste_day**: 我有一些气溶胶喷雾罐和夏季维护剩余的旧泳池化学品。由于这些似乎具有危险性，在波士顿我应该把它们送到哪里？关于容器尺寸或标签，我需要遵守哪些具体规定？ → 零废弃日
这些危险化学品和气溶胶罐需要特殊的投放活动，因为它们不能放入常规垃圾桶或回收箱。
准备工作：确保容器贴有标签，每个容器不超过 5 加仑，总携带量不超过 20 加仑，并凭带照片的身份证件或公用事业账单证明波士顿居民身份。
- **expected recycling / answered recycling**: 我有一些干净的旧办公用纸和几个干净干燥的马尼拉信封。这些可以放入蓝色回收桶吗？ → 流向：蓝色回收桶
理由：波士顿接受干净、干燥的办公用纸和马尼拉信封放入蓝色回收桶，信封上的透明窗口也是可以接受的。
准备：在放入回收桶之前，请保持纸张和信封干净干燥。
- **expected recycling / answered recycling**: 我有一张用来烤蔬菜的锡箔纸，上面有烧焦的痕迹和油渍。如果我用肥皂擦洗它，它可以放入蓝色回收箱吗？还是说烤过的锡箔纸只能当作垃圾处理？ → 流向：蓝色回收车
理由：波士顿的回收计划接受干净的锡箔纸。
准备工作：擦掉食物残渣并将其揉成球状。
- **expected recycling / answered recycling**: 我们刚拆开一堆亚马逊快递箱，但里面还有一些泡沫塑料包装材料；我该如何处理这些纸板？ → 投放方式：蓝色回收车
理由：干净干燥的纸板可被回收，但必须先移除泡沫塑料包装材料。
准备：清空箱内所有泡沫塑料和塑料，然后将纸箱压扁；如果您有多余的纸板，请将其捆扎好（长度不超过 3 英尺）并放置在回收车旁。
- **expected recycling / answered recycling**: 我刚收到一个巨大的亚马逊快递，里面有一个大纸箱，还有一些气泡膜和泡沫填充物。处理这些有什么讲究吗？ → 投放位置：蓝色回收车
理由：波士顿的回收计划接受干净、干燥的纸箱（如亚马逊 shipments）。
准备工作：清空所有气泡膜和泡沫填充物（这些应扔进垃圾桶），然后将纸箱压扁；如果您有多余的纸板，请将其捆扎并系好，高度控制在 3 英尺以下，放置在回收车旁。
- **expected recycling / answered recycling**: 我有一个披萨盒——我把饼边拿出来了，但纸板还是油油的。它应该扔到哪里？ → 蓝色回收桶。波士顿的食物垃圾桶不接收披萨盒；它们属于可回收物。准备步骤：取出剩余食物和饼边（这些放入食物垃圾桶）。
- **expected recycling / answered recycling**: 我有一些捆扎好的旧报纸，可以直接放在蓝色垃圾桶旁边吗？ → 蓝色回收车。接受纸张。准备要求：保持清洁干燥。
- **expected recycling / answered recycling**: 我有一个披萨盒，里面没有食物了，只有纸板上的油渍。这是应该放入厨余垃圾桶还是蓝色回收车？ → 放入蓝色回收车。波士顿的厨余垃圾桶不收披萨盒；它们属于可回收物。准备工作：取出剩余的食物和饼边（这些放入厨余垃圾桶）。
- **expected None / answered None**: 我的地下室里堆满了过期的化学品和旧电子产品，比如一个坏的烤面包机和一些缠绕的电线。波士顿是否有特定的活动可以让我一次性处理掉所有这些危险物品？ → 零废物日
波士顿定期举办“零废物日”活动，专门接收电池、电子产品和化学品进行安全处置。
准备工作：收集您过期的化学品、损坏的电子产品和电线，并在上午 8:30 至中午 12 点之间将其带到下一个scheduled 活动举办地，即中央 PWD 设施或西罗克斯伯里（W. Roxbury）PWD。
- **expected recycling / answered recycling**: 有一个来自杂货店的纸袋，里面有一些碎屑和一点糕点留下的油渍；这个应该放入厨余垃圾还是可回收物？ → 蓝色回收桶。纸袋是可接受的。准备：抖掉碎屑并去除任何油渍，以保持纸袋清洁干燥。
