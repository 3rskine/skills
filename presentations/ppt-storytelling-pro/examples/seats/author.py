"""One-minute decision example. This writes only the canonical v5 plan."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
from briefing import Briefing


def brief():
    b=Briefing(audience='系辦活動承辦人',intent='下場活動是否加席？',scope='單場虛構活動',
               takeaway='先維持 120 席，同時查候補意願與實際出席。',strategy='分清場地、名單和未滿足的需求。',
               acceptance='能解釋為何 30 人候補與 18 席空位可同時發生。',limit=60,reserve=5)
    b.add('empty',title='150 人報名，當天仍有 18 席空位',question='座位真的不夠嗎？',
          source='題設有 150 人報名，120 人取得名額，30 人候補。當天 102 人出席，場地 120 席。',
          kind='illustration',example_label='模擬案例',boundary='單場結果無法預測下一場的需求。',
          visual='每點一席。102 個實心圓、18 個空心方格。',token='85%',test='使用率的分母是誰？',
          say='一百五十人報名，比座位多三十人。但當天只有一百零二人到場，空了十八席。我建議下一場先維持一百二十席。',
          cue='指向空心方格，強調這是當日空席。',seconds=17)
    b.add('list',title='名單推算有 117 人，實到 102 人',question='取消和遞補後，名單如何變化？',
          source='原有 120 人，18 人取消，候補依次遞補 15 人。若無其他異動，名單推算 117 人，與出席數差 15 人。',
          kind='illustration',example_label='模擬案例',boundary='差額無法證明是哪些人缺席或為何未到。',
          visual='逐步列示名單加減，實到另列。',token='−18',test='兩個 15 可否當成同一群人？',
          say='原名單有一百二十人，十八人取消，候補補上十五人。若沒有其他異動，名單推算是一百一十七人，比實到多十五人。沒有逐人紀錄，不能說少來的就是候補者。',
          cue='先讀算式，再指出名單和實到是兩種紀錄。',seconds=22,
          follows=[('empty','名單沒有其他異動','重建名單，另和實到人數比較。')])
    b.add('next',title='下一場先維持 120 席，試辦出席確認',question='何時值得重新評估加席？',
          source='本例提出會前詢問正取及候補意願、會後比對實到的方案。若仍有需求未滿足，再核算增加座位的成本。',
          kind='design',example_label='模擬案例',boundary='這是待測提案，沒有成效數據。',
          visual='會前、會後兩步，底部列出加席條件。',token='候補意願',test='座位用滿還要再看哪項資訊？',
          say='會前確認正取和候補的出席意願，依序遞補。活動後再比對實到。如果座位用滿，還有人願意來卻沒名額，再評估加席。',
          cue='停在重新評估條件，請承辦人確認。',seconds=16)
    return b


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    brief().save(parser.parse_args().output)
