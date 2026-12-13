import math
import streamlit as st
import matplotlib.pyplot as plt


def analiz(V, seri, paralel):
    if not all(math.isfinite(x) and x > 0 for x in [V] + seri + paralel):
        raise ValueError('Gerilim ve dirençler sonlu ve sıfırdan büyük olmalı.')
    if not seri and not paralel:
        raise ValueError('En az bir direnç girin.')
    R_par = 1 / sum(1 / r for r in paralel) if paralel else 0
    R_esd = sum(seri) + R_par
    I = V / R_esd
    V_par = I * R_par
    sonuc = [(r, I * r, I) for r in seri]
    sonuc += [(r, V_par, V_par / r) for r in paralel]
    return R_esd, I, sonuc


def sema_ciz(V, seri, paralel):
    fig, ax = plt.subplots(figsize=(9, 3))
    n = len(seri) + len(paralel)
    son = 2 * n if paralel else 2 * n + 1
    # Kaynak ve üst/alt iletkenler
    ax.plot([0, 0, son], [1.3, 2, 2], 'k')
    ax.plot([0, 0, son], [0.7, 0, 0], 'k')
    ax.add_patch(plt.Circle((0, 1), 0.3, facecolor='white', edgecolor='k', zorder=3))
    ax.text(0, 1.12, '+', ha='center', va='center')
    ax.text(0, 0.88, '−', ha='center', va='center')
    ax.text(-0.45, 1, f'{V:g} V', ha='right', va='center')
    if not paralel:
        ax.plot([son, son], [0, 2], 'k')
    for i, r in enumerate(seri + paralel):
        x = 2 * (i + 1)
        if i < len(seri):
            ax.add_patch(plt.Rectangle((x - 0.5, 1.85), 1, 0.3, facecolor='white', edgecolor='k', zorder=3))
            ax.text(x, 2.25, f'R{i+1}={r:g} Ω', ha='center')
        else:
            ax.plot([x, x], [0, 2], 'k')
            ax.add_patch(plt.Rectangle((x - 0.15, 0.6), 0.3, 0.8, facecolor='white', edgecolor='k', zorder=3))
            ax.text(x + 0.25, 1, f'R{i+1}={r:g} Ω', va='center', fontsize=9)
            ax.plot([x, x], [0, 2], 'ko', markersize=3)
    ax.set_xlim(-1.5, son + 2)
    ax.set_ylim(-0.4, 2.7)
    ax.set_aspect('equal')
    ax.axis('off')
    return fig


def sayilara_cevir(metin):
    return [float(x) for x in metin.split(',') if x.strip()]


def main():
    st.set_page_config(page_title='Codelectrical', page_icon='⚡')
    st.title('⚡ Codelectrical')
    st.caption('EEE303 — DC Direnç Devresi Analizi')
    tur = st.radio('Devre türü', ['Seri', 'Paralel', 'Karma'], horizontal=True)
    V = st.number_input('Kaynak gerilimi (V)', value=12.0)
    if tur == 'Karma':
        seri_metin = st.text_input('Seri dirençler (Ω, virgülle)', '100')
        paralel_metin = st.text_input('Paralel gruptaki dirençler (Ω, virgülle)', '200, 300')
    else:
        metin = st.text_input('Dirençler (Ω, virgülle ayırın)', '100, 200, 300')
        seri_metin, paralel_metin = (metin, '') if tur == 'Seri' else ('', metin)
    if st.button('Analiz et'):
        try:
            seri, paralel = sayilara_cevir(seri_metin), sayilara_cevir(paralel_metin)
            if tur == 'Karma' and (not seri or not paralel):
                raise ValueError('Karma devre için her iki gruba da direnç girin.')
            R_esd, I, sonuc = analiz(V, seri, paralel)
            fig = sema_ciz(V, seri, paralel)
            st.pyplot(fig)
            plt.close(fig)
            st.write(f'**Eşdeğer direnç:** {R_esd:.4g} Ω | **Toplam akım:** {I:.4g} A | **Toplam güç:** {V * I:.4g} W')
            tablo = [{'Eleman': f'R{i+1}', 'R (Ω)': r, 'V (V)': round(v, 6), 'I (A)': round(akim, 6), 'P (W)': round(v * akim, 6)} for i, (r, v, akim) in enumerate(sonuc)]
            st.table(tablo)
            fig, ax = plt.subplots()
            ax.bar([t['Eleman'] for t in tablo], [v * a for _, v, a in sonuc])
            ax.set_ylabel('Güç (W)')
            st.pyplot(fig)
            plt.close(fig)
        except ValueError as hata:
            st.error(f'Geçersiz giriş: {hata}')


if __name__ == '__main__':
    main()
