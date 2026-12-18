from ikony import ik,I
def hlava(stitek,h1,popis,pol,extra=''):
    """pol = [(id, ikona, název, podnázev, krátký název do MENU 2)]"""
    mat=''.join(f'<a href="#{k}"><span class="m-hl">{ik(I[i])}<b>{t}</b></span><small>{p}</small>{ik(I["sipka"],"m-sipka")}</a>' for k,i,t,p,_ in pol)
    kot=''.join(f'<a href="#{k}">{ik(I[i])}<span>{kr}</span></a>' for k,i,t,p,kr in pol)
    n=len(pol);sl=n if n<=6 else -(-n//2)
    return f'''<section class="stranka-hlava"><div class="wrap"><span class="stitek">{stitek}</span><h1>{h1}</h1><p>{popis}</p>{extra}
<nav class="matice" style="--sl:{sl}" aria-label="Rozcestník stránky">{mat}</nav></div></section>
<nav class="kotvy" aria-label="Sekce stránky"><div class="wrap"><button type="button" class="kotvy-prep" aria-expanded="false"><span>Na této stránce</span><b></b></button><div class="kotvy-pol">{kot}</div></div></nav>'''
