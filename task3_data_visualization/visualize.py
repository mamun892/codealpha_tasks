"""Generate a reproducible visual story for hockey team-season results."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'outputs'; OUT.mkdir(exist_ok=True)
sns.set_theme(style='whitegrid', font_scale=1.0)
def main():
    df=pd.read_csv(ROOT/'data'/'cleaned_hockey.csv')
    year=df.groupby('year').goals_for.mean()
    top=df.nlargest(5,'win_pct').assign(label=lambda d:d.team+' ('+d.year.astype(str)+')').sort_values('win_pct')
    def distribution(ax):
        sns.histplot(df.win_pct,bins=10,ax=ax,color='#287C8E',edgecolor='white'); ax.xaxis.set_major_formatter(mtick.PercentFormatter(1)); ax.set(xlabel='Win percentage',ylabel='Team-seasons',title='Distribution of win percentages')
    def trend(ax):
        ax.plot(year.index,year.values,marker='o',linewidth=2.5,color='#287C8E'); ax.set_xticks(year.index); ax.set(xlabel='Season year',ylabel='Average goals for',title='Average season scoring'); ax.set_ylim(0, max(year)*1.22)
        for x,y in year.items(): ax.annotate(f'{y:.1f}',(x,y),xytext=(0,9),textcoords='offset points',ha='center')
    def ranking(ax):
        ax.barh(top.label,top.win_pct,color='#287C8E'); ax.xaxis.set_major_formatter(mtick.PercentFormatter(1)); ax.set(xlim=(0,.8),xlabel='Win percentage',title='Five highest win percentages');
        for i,v in enumerate(top.win_pct): ax.text(v+.01,i,f'{v:.1%}',va='center',fontsize=9)
    def association(ax):
        sns.regplot(data=df,x='goal_diff',y='win_pct',ax=ax,ci=None,scatter_kws={'alpha':.7,'s':40},line_kws={'color':'#B45F3A'},color='#287C8E'); ax.yaxis.set_major_formatter(mtick.PercentFormatter(1)); ax.set(xlabel='Goal difference (GF − GA)',ylabel='Win percentage',title='Scoring margin and winning')
    charts=[('win_distribution',distribution),('scoring_trend',trend),('top_team_seasons',ranking),('goal_difference_scatter',association)]
    for name,plot in charts:
        fig,ax=plt.subplots(figsize=(9,5)); plot(ax); fig.tight_layout(); fig.savefig(OUT/f'{name}.png',dpi=180,bbox_inches='tight'); plt.close(fig)
    fig,axs=plt.subplots(2,2,figsize=(15,10)); fig.patch.set_facecolor('#F4F7F8')
    fig.suptitle('HOCKEY PERFORMANCE | 1990–1992',x=.06,y=.98,ha='left',fontsize=24,fontweight='bold',color='#183C48')
    fig.text(.06,.935,f'{len(df)} team-seasons     |     {df.win_pct.mean():.1%} average win rate     |     {df.win_pct.max():.1%} highest win rate',fontsize=13,color='#345B67')
    for (_,plot),ax in zip(charts,axs.flat): plot(ax)
    fig.subplots_adjust(left=.18,right=.95,top=.86,bottom=.09,hspace=.48,wspace=.65)
    fig.text(.06,.025,'Source: Scrape This Site • Historical season totals; not per-game measures • Association is not causation',fontsize=10,color='#345B67')
    fig.savefig(OUT/'hockey_dashboard.png',dpi=180,bbox_inches='tight'); plt.close(fig)
    print('Generated 4 charts and one dashboard in outputs/')
if __name__=='__main__': main()
