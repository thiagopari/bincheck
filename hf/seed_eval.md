# Rule check: seed.jsonl

Adaption evaluation: score before 6.0, after 7.4, improvement 23.3%

| Lang | Rows | With a rule | Agree (after) | Agree (seed before) | Unclassified |
|---|---|---|---|---|---|
| en | 72 | 72 | 44% | – | 1 |
| es | 72 | 64 | 47% | – | 2 |
| pt | 72 | 68 | 47% | – | 0 |
| zh | 72 | 68 | 43% | – | 2 |

Publish filter: kept 139 of 288 rows (agree with their rule or have none); dropped 149 rule mismatches.

## Spot check (10 random rows per language; mark wrong answers by hand)

### en
- **expected recycling / answered recycling**: Can a yogurt cup with a bit of yogurt left go in recycling? → Generally, **no**, you should not put a yogurt cup with yogurt still inside directly into the recycling bin.

Recycling facilities rely on clean materials to create new products. If a container has significant food resid
- **expected recycling / answered recycling**: Can I put moving boxes in recycling or do they need special pickup? → In most cases, **yes, you can put moving boxes in your standard curbside recycling bin**, provided they are made of corrugated cardboard. They generally do not require a special pickup unless you have an exceptionally la
- **expected recycling / answered recycling**: Do empty cereal boxes go in the blue bin? → **Yes, in most municipal recycling programs, empty cereal boxes go in the blue bin.**

Cereal boxes are typically made from **paperboard** (a type of thin cardboard), which is widely accepted in curbside recycling. Howev
- **expected special_pickup / answered zero_waste_day**: How do I get rid of an old flat-screen TV? → Getting rid of an old flat-screen TV requires special care because they contain hazardous materials (like lead and mercury) and cannot simply be thrown in the regular trash in most places. Here are the best, most respons
- **expected zero_waste_day / answered None**: Rechargeable AA batteries, same as regular ones? → The short answer is: **Physically, they fit the same, but electrically and chemically, they are quite different.**

You can almost always swap them in devices designed for AA batteries, but there are important distinctio
- **expected recycling / answered recycling**: Empty glass pickle jar, blue cart? → Yes, an **empty glass pickle jar** typically goes in the **blue cart** (recycling), but there are a few important steps to follow first:

1.  **Rinse it out**: Make sure the jar is free of food residue, brine, and labels
- **expected trash / answered trash**: Half a can of latex wall paint, where does it go? → Disposing of half a can of latex (water-based) wall paint depends entirely on your local regulations and the condition of the paint. Unlike oil-based paints, latex paint is generally not considered hazardous waste, but i
- **expected zero_waste_day / answered store_dropoff**: Where do I get rid of an old laptop in Boston? → To get rid of an old laptop in Boston, you have several responsible options ranging from free drop-offs at retail stores to specialized e-waste recyclers and donation centers. Since laptops are considered electronics, th
- **expected zero_waste_day / answered trash**: Where do NiCd batteries go? → **NiCd (Nickel-Cadmium) batteries must never be thrown in regular household trash or recycling bins.**

Because they contain **cadmium**, a toxic heavy metal that is hazardous to human health and the environment, they ar
- **expected trash / answered zero_waste_day**: Is water-based latex paint hazardous waste? → Generally, **water-based latex paint is not considered hazardous waste** in most jurisdictions, including under United States federal regulations (EPA).

Unlike oil-based paints, varnishes, or solvents which contain vola

### es
- **expected recycling / answered food_waste**: ¿Puede ir al reciclaje un envase de yogur con un poco de yogur sobrando? → **No, no debes tirar un envase de yogur con restos de comida directamente al contenedor amarillo.**

Para que el reciclaje sea efectivo y no contamine otros materiales, es fundamental seguir estos pasos antes de desechar
- **expected donate / answered recycling**: Juego de platos de cerámica antiguos pero intactos, ¿reciclaje? → **Respuesta corta: NO los tires al contenedor de reciclaje habitual (ni al de vidrio ni al de envases).**

Aquí te explico detalladamente por qué y cuáles son las mejores opciones para tu juego de platos:

### 1. ¿Por qu
- **expected scrap_yard / answered recycling**: Sartén vieja, ¿puede ir al reciclaje con las latas? → **No, no debes tirar una sartén vieja al contenedor amarillo** (el de las latas y envases), aunque esté hecha de metal.

Aquí te explico por qué y dónde debes llevarla:

1.  **Diferencia de tamaño y composición**: El con
- **expected recycling / answered recycling**: ¿Es necesario enjuagar las latas de sopa antes de reciclarlas? → No es estrictamente necesario que las latas de sopa queden **perfectamente limpias** o brillantes como si fueran a volver a usarse para cocinar, pero **sí es muy recomendable enjuagarlas ligeramente** antes de reciclarla
- **expected trash / answered recycling**: Fuente para hornear de Pyrex agrietada, ¿reciclaje? → La respuesta corta y directa es: **No, una fuente de Pyrex agrietada NO debe ir al contenedor de reciclaje de vidrio.**

Aquí te explico detalladamente por qué y qué debes hacer con ella:

### ¿Por qué no se puede recicl
- **expected None / answered trash**: Congelador viejo en el sótano, ¿dónde va? → Un congelador viejo **no puede tirarse a la basura normal** ni dejarse en la calle sin más, ya que contiene gases refrigerantes y materiales aislantes peligrosos para el medio ambiente.

Dependiendo de tu situación, tien
- **expected recycling / answered recycling**: ¿Frasco de vidrio de encurtidos vacío, carrito azul? → Parece que estás describiendo dos objetos específicos, quizás para identificarlos en un contexto de reciclaje, organización o incluso como parte de una adivinanza o lista.

Aquí tienes un desglose de lo que mencionas:

1
- **expected trash / answered zero_waste_day**: ¿Las baterías de botón para audífonos son basura o residuos peligrosos? → Las baterías de botón para audífonos se clasifican técnicamente como **residuos peligrosos** (o residuos especiales), y no deben tratarse como basura común.

La razón principal es su composición química. La gran mayoría 
- **expected trash / answered recycling**: ¿Se pueden reciclar las perchas de alambre para ropa? → La respuesta corta es: **generalmente no se pueden reciclar en el contenedor azul de reciclaje doméstico**, pero sí existen formas específicas de gestionarlas correctamente.

Aquí te explico los detalles y las opciones d
- **expected recycling / answered food_waste**: ¿Una caja de pizza grasosa va al reciclaje o al compost en Boston? → En Boston, una caja de pizza grasosa **no debe ir al reciclaje ni al compost**; debe desecharse en la **basura común** (trash).

Aquí te explico por qué según las reglas del Departamento de Obras Públicas de Boston (BPD)

### pt
- **expected trash / answered trash**: Pilha de lítio tipo moeda plana de um chaveiro, lixo? → **Sim, é considerado lixo perigoso e não pode ser descartado no lixo comum.**

Essas pilhas de lítio tipo moeda (comuns em chaveiros, relógios e calculadoras, geralmente modelos CR2032, CR2025, etc.) contêm componentes q
- **expected trash / answered recycling**: Botijão de propano vazio da minha churrasqueira, para onde ele vai? → Quando você entrega um botijão de gás (GLP) vazio na sua churrasqueira para ser trocado por um cheio, ele não é descartado nem enviado para um aterro sanitário. O destino dele segue um ciclo logístico industrial rigoroso
- **expected trash / answered recycling**: Óleo de motor usado de uma troca de óleo, para onde ele vai? → O destino do óleo de motor usado após uma troca depende inteiramente de **como o descarte foi realizado**. Existem dois cenários principais: o correto (reciclagem) e o incorreto (poluição).

### 1. O Caminho Correto: A R
- **expected trash / answered recycling**: Quebrei uma caneca de cerâmica, os pedaços podem ir para a reciclagem de vidro? → **Não, os pedaços de uma caneca de cerâmica não devem ser colocados na reciclagem de vidro.**

Embora ambos pareçam materiais duros e quebradiços, a cerâmica e o vidro têm composições químicas e, principalmente, **pontos
- **expected trash / answered recycling**: Como me livrar de uma televisão de tela plana antiga? → Descartar uma televisão de tela plana antiga requer cuidados especiais, pois ela contém componentes eletrônicos e materiais (como mercúrio nas lâmpadas de backlight ou chumbo nas soldas) que podem ser prejudiciais ao mei
- **expected recycling / answered recycling**: Posso colocar caixas de mudança na reciclagem ou elas precisam de coleta especial? → A resposta curta é: **sim, você pode colocar caixas de mudança na reciclagem**, mas existem algumas regras importantes para garantir que elas sejam realmente recicladas e não rejeitadas.

As caixas de mudança são feitas 
- **expected donate / answered recycling**: Conjunto de pratos de cerâmica antigos, mas intactos, reciclagem? → A resposta curta é: **não, pratos de cerâmica não podem ir para a reciclagem comum (lixeira de vidro).**

Como os seus pratos estão intactos e são antigos, o descarte deve ser a última opção. Veja abaixo o que fazer com 
- **expected trash / answered recycling**: Devo coletar tampas de garrafa para reciclagem? → **Sim, você deve coletar as tampas de garrafa para reciclagem**, mas a forma correta de fazer isso depende das regras da sua cidade e do tipo de material.

Aqui está o que você precisa saber para fazer da maneira mais ef
- **expected trash / answered zero_waste_day**: A tinta látex à base de água é considerada resíduo perigoso? → De modo geral, a **tinta látex à base de água não é considerada um resíduo perigoso**, desde que tenha sido devidamente tratada antes do descarte.

A classificação de periculosidade depende principalmente da composição q
- **expected recycling / answered recycling**: Uma caixa de pizza engordurada vai para a reciclagem ou para a compostagem em Boston? → Em Boston, uma caixa de pizza engordurada **não deve ir para a reciclagem**, mas sim para o **composto (orgânicos)** ou, na ausência desse serviço, para o lixo comum.

A razão para isso é que a gordura e o queijo derreti

### zh
- **expected zero_waste_day / answered zero_waste_day**: 换油产生的废机油去哪里处理？ → 换油产生的废机油属于**国家规定的危险废物**（通常归类为 HW08 废矿物油），严禁随意倾倒、掩埋或混入生活垃圾。其处理必须遵循严格的法律法规，通过正规渠道进行回收和无害化处置。

废机油的正规流向和处理方式主要包括以下几个环节：

### 1. 收集与暂存
*   **产生源头**：汽车维修厂、4S 店、工厂设备维护部门等是主要的产生源。
*   **规范操作**：这些单位必须建立专门的**危险废物暂存间**，使用符合标准的防渗漏容
- **expected trash / answered recycling**: 旧的 VHS 录像带和破损的花园软管，应该扔到哪里？ → 这两样物品都属于**不可回收的混合废弃物**，通常不能直接投入普通的纸张、塑料或金属回收箱中。具体的处理方式取决于您所在地区的垃圾分类规定，但通用的处理原则如下：

### 1. 旧的 VHS 录像带
VHS 录像带由多种材料组成（塑料外壳、内部的聚酯薄膜磁带、金属卷轴等），且紧密粘合在一起，极难分离回收。
*   **分类归属**：通常归类为**其他垃圾**（干垃圾）或**不可回收垃圾**。
*   **处理建议**：
    *  
- **expected recycling / answered recycling**: 铝箔派盘，可回收吗？ → **铝箔派盘通常是可以回收的**，因为铝是一种极具价值的可再生金属，理论上可以无限次循环利用而不损失其品质。

不过，要成功将其投入回收流程，必须满足一个关键前提：**彻底清洁**。回收设施在处理金属时，如果容器内残留有食物油脂、糖分或派皮碎屑，这些有机物质会污染整批回收材料，甚至损坏分拣设备。因此，在丢弃前，你需要将派盘内的食物残渣刮干净，并用洗洁精和水清洗，确保表面没有明显的油污或食物残留。清洗后，最好将其揉成一个紧实的铝球，这样既
- **expected recycling / answered recycling**: 我可以把搬家纸箱放入回收箱吗，还是需要特别预约收取？ → 搬家紙箱通常**可以放入資源回收**，但是否需要「特別預約」取決於您的所在地規定、紙箱的數量與狀況。以下是綜合台灣各地環保單位的常見做法與建議：

### ✅ 一般情況下（少量、乾淨的紙箱）：
- **可直接交給資源回收車**，無需預約。
- 請先將紙箱：
  - 拆平、壓扁以節省空間；
  - 去除膠帶、塑膠封膜、釘書針等非紙類雜物；
  - 確保乾燥、無油污或食物殘留（例如披薩盒若沾油則不適合回收）。
- 在當地固定的資源回收日與時
- **expected zero_waste_day / answered recycling**: 小型露营丙烷气罐可回收吗？ → 小型露营丙烷气罐（通常指 100g-450g 的便携式气罐）**不能直接放入普通的家庭可回收垃圾桶中**。

这是因为即使你觉得气罐已经用完了，内部往往仍残留有高压丙烷气体。如果直接投入普通回收车或压缩处理，气罐在受压或高温下极易发生**爆炸或引发火灾**，对环卫工人和回收设施造成严重安全隐患。此外，这类气罐通常由钢或铝制成，虽然材质本身可回收，但必须先经过专业的排气和穿孔处理。

**正确的处理步骤如下：**

1.  **确认排空*
- **expected recycling / answered food_waste**: 在波士顿，油腻的披萨盒是属于可回收物还是堆肥？ → 在波士顿，处理油腻披萨盒的正确方式取决于盒子的污染程度，但总体原则是：**严重油腻的盒子不应放入蓝色回收桶，而应作为堆肥或垃圾处理；只有干净的部分才可以回收。**

以下是具体的操作指南：

**1. 蓝色回收桶（Recycling Bin）**
*   **不可回收：** 如果披萨盒被油脂、奶酪或食物残渣严重污染，**不能**放入蓝色的单流回收桶。油脂会污染整批回收纸浆，导致回收失败。波士顿市政府明确指出，受食物污染的纸板箱不属于可回
- **expected trash / answered recycling**: 塑料瓶盖应该扔到哪里？ → 塑料瓶盖通常属于**可回收物**。

虽然瓶盖和瓶身都是塑料材质，但在实际回收处理中，由于两者使用的塑料类型不同（瓶身多为 PET，瓶盖多为 PP 或 HDPE），且密度差异导致在清洗分离工艺中行为不同，因此**建议将瓶盖拧下后单独投放**。

具体操作建议如下：
1.  **清空残留**：确保瓶内液体已倒空，瓶盖内无残留液体。
2.  **无需清洗**：一般不需要特意水洗，保持干燥即可（若当地政策有严格要求则按需清洗）。
3.  **
- **expected trash / answered recycling**: 我应该收集瓶盖进行回收吗？ → 是否应该收集瓶盖进行回收，答案**取决于你的目的和所在地的回收政策**。简单来说：**如果是日常垃圾分类，通常建议将瓶盖拧回瓶身一起投放；如果是为了参与特定的公益项目，则可以单独收集。**

为了给你最准确的建议，我们需要先了解一个技术细节：**瓶子和瓶盖通常是由不同的塑料制成的。** 瓶身通常是 PET（聚对苯二甲酸乙二醇酯，#1），透明且易于回收；而瓶盖通常是 PP（聚丙烯，#5）或 HDPE（高密度聚乙烯，#2），质地更硬且熔点更
- **expected trash / answered recycling**: Pyrex 烤盘裂了，可以回收吗？ → **不可以**，裂了的 Pyrex 烤盘**不能**放入普通的玻璃回收箱中。

虽然 Pyrex 看起来像普通玻璃，但它的材质是**耐热玻璃**（通常是硼硅酸盐玻璃或经过化学强化的钠钙玻璃）。这种玻璃的熔点、热膨胀系数和化学成分都与普通的瓶罐玻璃（如饮料瓶、食品罐）完全不同。

如果将其混入普通玻璃回收流中，会产生以下严重后果：
*   **污染整批回收料**：由于耐热玻璃的熔点更高，它在普通玻璃的熔炉中无法完全熔化，会形成杂质或未熔化
- **expected trash / answered trash**: 打印机坏了，可以扔进垃圾桶或回收箱吗？ → **不可以直接将打印机扔进普通垃圾桶或回收箱。**

打印机属于**电子废弃物（E-waste）**，其中含有多种对环境有害的物质（如铅、汞、镉等重金属）以及难以降解的塑料部件。如果随意丢弃，这些有毒物质可能会渗入土壤和地下水，造成严重的环境污染。此外，普通的生活垃圾回收系统通常不具备处理复杂电子设备的能力，强行混入可能会损坏回收设施或引发安全隐患。

为了安全、合规且环保地处理坏掉的打印机，建议您采取以下几种方式：

1.  **联系
