"""Local-only recurring expense budget calculator with localized controls."""
import html,json
B={
"en":["Monthly payments total","Quarterly payments total","Annual payments total","Total per year","Monthly average","Calculate","Enter valid nonnegative amounts."],
"de":["Monatszahlungen gesamt","Quartalszahlungen gesamt","Jahreszahlungen gesamt","Gesamt pro Jahr","Monatsdurchschnitt","Berechnen","Gültige nichtnegative Beträge eingeben."],
"ja":["月払い合計","四半期払い合計","年払い合計","年間総額","月平均","計算する","0以上の有効な金額を入力してください。"],
"fr":["Total des paiements mensuels","Total des paiements trimestriels","Total des paiements annuels","Total par an","Moyenne mensuelle","Calculer","Saisissez des montants valides, positifs ou nuls."],
"es":["Total de pagos mensuales","Total de pagos trimestrales","Total de pagos anuales","Total al año","Promedio mensual","Calcular","Introduce importes no negativos válidos."],
"zh-hans":["月费合计","季度费合计","年费合计","全年总额","月均费用","计算","请输入有效的非负金额。"],
"zh-hant":["月費合計","季費合計","年費合計","全年總額","月均費用","計算","請輸入有效的非負金額。"],
"pt-br":["Total mensal","Total trimestral","Total anual","Total por ano","Média mensal","Calcular","Informe valores válidos não negativos."],
"it":["Totale mensile","Totale trimestrale","Totale annuale","Costo totale annuo","Media mensile","Calcola","Inserisci importi non negativi validi."],
"ko":["월간 요금 합계","분기 요금 합계","연간 요금 합계","연간 총비용","월평균","계산","0 이상의 유효한 금액을 입력하세요."],
"nl":["Totaal maandbetalingen","Totaal kwartaalbetalingen","Totaal jaarbetalingen","Totaal per jaar","Maandgemiddelde","Berekenen","Voer geldige niet-negatieve bedragen in."],
"cs":["Součet měsíčních plateb","Součet čtvrtletních plateb","Součet ročních plateb","Roční náklad celkem","Měsíční průměr","Vypočítat","Zadejte platné nezáporné částky."],
"tr":["Aylık ödemeler toplamı","Üç aylık ödemeler toplamı","Yıllık ödemeler toplamı","Yıllık toplam maliyet","Aylık ortalama","Hesapla","Geçerli, negatif olmayan tutarlar girin."],
"sv":["Månadsbetalningar totalt","Kvartalsbetalningar totalt","Årsbetalningar totalt","Totalt per år","Månadssnitt","Beräkna","Ange giltiga belopp som inte är negativa."],
"da":["Månedsbetalinger i alt","Kvartalsbetalinger i alt","Årsbetalinger i alt","Samlet pr. år","Månedligt gennemsnit","Beregn","Indtast gyldige ikke-negative beløb."],
"nb":["Månedsbetalinger totalt","Kvartalsbetalinger totalt","Årsbetalinger totalt","Totalt per år","Månedlig gjennomsnitt","Beregn","Oppgi gyldige ikke-negative beløp."],
"fi":["Kuukausimaksut yhteensä","Neljännesvuosimaksut yhteensä","Vuosimaksut yhteensä","Vuoden kokonaiskustannus","Kuukausikeskiarvo","Laske","Syötä kelvolliset ei-negatiiviset summat."],
"pl":["Suma opłat miesięcznych","Suma opłat kwartalnych","Suma opłat rocznych","Łącznie na rok","Średnia miesięczna","Oblicz","Wprowadź prawidłowe kwoty nieujemne."],
"hu":["Havi díjak összesen","Negyedéves díjak összesen","Éves díjak összesen","Éves teljes költség","Havi átlag","Számítás","Adj meg érvényes nem negatív összegeket."],
"hr":["Ukupne mjesečne naknade","Ukupne tromjesečne naknade","Ukupne godišnje naknade","Ukupni godišnji trošak","Mjesečni prosjek","Izračunaj","Unesite valjane nenegativne iznose."],
"id":["Total pembayaran bulanan","Total pembayaran triwulanan","Total pembayaran tahunan","Total per tahun","Rata-rata bulanan","Hitung","Masukkan nominal nonnegatif yang valid."],
"ar":["إجمالي الدفعات الشهرية","إجمالي دفعات ربع السنة","إجمالي الدفعات السنوية","إجمالي التكلفة السنوية","المتوسط الشهري","احسب","أدخل مبالغ صحيحة غير سالبة."],
"he":["סך התשלומים החודשיים","סך התשלומים הרבעוניים","סך התשלומים השנתיים","סך העלות השנתית","ממוצע חודשי","חישוב","הזינו סכומים תקינים שאינם שליליים."]
}
def budget_tool(lang):
 L=B[lang]; h=html.escape
 inp=''.join(f'<label>{h(L[i])}<input id="budget-{i}" type="number" min="0" max="1000000000" step="0.01" inputmode="decimal" value="0"></label>' for i in range(3))
 return f'''<section aria-label="{h(L[5])}" style="border:1px solid #ccc;padding:18px;margin:24px 0;border-radius:12px"><style>label{{display:block;margin-bottom:14px}}input{{display:block;width:100%;max-width:100%;box-sizing:border-box;padding:10px;border:1px solid #777;border-radius:6px;font-size:16px;direction:ltr}}output{{display:block;white-space:pre-wrap;margin-top:15px}}button{{padding:10px 20px;font-size:16px;cursor:pointer}}</style>{inp}<button type="button" id="budget-calc">{h(L[5])}</button><output aria-live="polite" id="budget-result"></output></section><script>(()=>{{const labels={json.dumps(L,ensure_ascii=False)}, out=document.querySelector('#budget-result');document.querySelector('#budget-calc').addEventListener('click',()=>{{try{{const vals=[0,1,2].map(i=>{{const raw=document.querySelector('#budget-'+i).value,x=Number(raw);if(raw===''||!Number.isFinite(x)||x<0||x>1e9)throw 0;return x}});const total=vals[0]*12+vals[1]*4+vals[2],fmt=n=>new Intl.NumberFormat({json.dumps(lang)},{{minimumFractionDigits:2,maximumFractionDigits:2,numberingSystem:'latn'}}).format(n);out.textContent=labels[3]+': '+fmt(total)+'\\n'+labels[4]+': '+fmt(total/12);}}catch(_){{out.textContent=labels[6]}}}})}})()</script>'''
