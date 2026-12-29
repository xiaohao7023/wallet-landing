"""Anonymous client-side calculators; no storage, transmission or external script."""
import html,json
LABELS={
'en':['Monthly price','Annual price','Annual total if paid monthly','Annual plan price','Monthly total minus annual plan','Expiry date','Review lead days','Days remaining (negative = expired)','Personal review date','Calculate','Enter valid nonnegative amounts or dates.'],
'de':['Monatspreis','Jahrespreis','Jahressumme bei Monatszahlung','Jahresabo','Monatssumme minus Jahresabo','Ablaufdatum','Vorlauf in Tagen','Resttage (negativ = abgelaufen)','Persönlicher Prüftermin','Berechnen','Gültige nichtnegative Beträge oder Daten eingeben.'],
'ja':['月額料金','年額料金','月額払いの年間合計','年額プラン','月額払いの年間合計 − 年額プラン','有効期限','確認の前倒し日数','残り日数（負数は期限切れ）','確認日','計算する','有効な金額（0以上）または日付を入力してください。'],
'fr':['Prix mensuel','Prix annuel','Total annuel en mensualités','Prix du forfait annuel','Total en mensualités moins forfait annuel','Date d’expiration','Délai de vérification (jours)','Jours restants (négatif = expiré)','Date de vérification personnelle','Calculer','Saisissez des montants positifs ou nuls, ou des dates valides.'],
'es':['Precio mensual','Precio anual','Total anual pagando por mes','Precio del plan anual','Total mensualizado menos plan anual','Fecha de caducidad','Días de margen','Días restantes (negativo = vencido)','Fecha de revisión personal','Calcular','Introduce importes no negativos o fechas válidas.'],
'zh-hans':['月费','年费','按月付费的全年总额','年费方案总额','月费全年总额减去年费','到期日期','提前检查天数','剩余天数（负数表示已过期）','个人检查日期','计算','请输入有效日期或非负金额。'],
'zh-hant':['月費','年費','按月付費的全年總額','年費方案總額','月費全年總額減去年費','到期日期','提前檢查天數','剩餘天數（負數表示已過期）','個人檢查日期','計算','請輸入有效日期或非負金額。']
}
def tool(slug,lang):
    if slug not in ('monthly-yearly-subscription-calculator','document-expiry-date-calculator'): return ''
    L=LABELS[lang]; h=html.escape
    calc=slug.startswith('monthly')
    fields=f'<label>{h(L[0])}<input id="a" type="number" min="0" step="0.01" inputmode="decimal"></label><label>{h(L[1])}<input id="b" type="number" min="0" step="0.01" inputmode="decimal"></label>' if calc else f'<label>{h(L[5])}<input id="a" type="date"></label><label>{h(L[6])}<input id="b" type="number" min="0" max="3650" step="1" value="30" inputmode="numeric"></label>'
    fmt=json.dumps(lang)
    labels=json.dumps(L,ensure_ascii=False)
    script=("if(!Number.isFinite(a)||!Number.isFinite(b)||a<0||b<0||a>1e9||b>1e9)throw 0;const f=n=>new Intl.NumberFormat("+fmt+",{maximumFractionDigits:2,minimumFractionDigits:2}).format(n);out.textContent=labels[2]+': '+f(a*12)+'\\n'+labels[3]+': '+f(b)+'\\n'+labels[4]+': '+f(a*12-b);") if calc else "const date=Date.parse(av+'T00:00:00Z');if(!Number.isFinite(date)||!Number.isInteger(b)||b<0||b>3650)throw 0;const now=new Date(),today=Date.UTC(now.getFullYear(),now.getMonth(),now.getDate()),review=new Date(date-b*86400000);out.textContent=labels[8]+': '+Math.round((date-today)/86400000)+'\\n'+labels[9]+': '+review.toISOString().slice(0,10);"
    return f'''<section aria-label="{h(L[10])}" style="border:1px solid #ccc;padding:18px;margin:24px 0;border-radius:12px"><style>label{{display:block;margin-bottom:14px}}input{{display:block;width:100%;max-width:100%;box-sizing:border-box;padding:10px;border:1px solid #777;border-radius:6px;font-size:16px}}output{{display:block;white-space:pre-wrap;margin-top:15px}}button{{padding:10px 20px;font-size:16px;cursor:pointer}}</style>{fields}<button type="button" id="calc">{h(L[10])}</button><output id="result" aria-live="polite"></output></section><script>(()=>{{const labels={labels},out=document.querySelector('#result');document.querySelector('#calc').addEventListener('click',()=>{{try{{const av=document.querySelector('#a').value,bv=document.querySelector('#b').value,a=Number(av),b=Number(bv);if(!av||!bv)throw 0;{script}}}catch(_){{out.textContent=labels[11]}}}});}})();</script>'''
