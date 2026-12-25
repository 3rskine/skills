"""示範圖以外的每一種元件。執行：python demo.py [輸出資料夾]"""
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from magazine import *

LINEAR = '''/*
 * 【循序搜尋】從第一格開始逐一比對
 *   a      已排序的陣列
 *   n      資料筆數
 *   回傳   找到的位置，找不到回傳 -1
 */
int linear(const int *a, int n, int key)
{
    for (int i = 0; i < n; i++)
        if (a[i] == key) return i;
    return -1;
}'''
BINARY = '''/*
 * 【二分搜尋】每次看中間那一格，丟掉不可能的一半
 *   [lo, hi)   key 還可能在的範圍
 */
int binary(const int *a, int n, int key)
{
    int lo = 0, hi = n;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] == key) return mid;
        if (a[mid] < key) lo = mid + 1;
        else              hi = mid;
    }
    return -1;
}'''

d = Doc('二分搜尋', '排版示範', '📖 查字典不會從第一頁開始翻', hero='#0f4c4f', ink='#0b3b3e',
        stats=[('O(n)', '循序搜尋的最壞情況'), ('O(log n)', '二分搜尋的最壞情況'), ('20 次', '一百萬筆最多比對幾次')],
        summary=[('問題是什麼', '資料一多，**逐一比對**就會越來越慢'), ('怎麼做到', '資料先排序，每次**丟掉一半**'), ('代價是什麼', '資料必須**保持排序**')],
        cover_extra=aside('這份範例', '示範 word-design 圖以外的每一種元件；大字句全份只用一次。'))
d.chapter('問題：逐一比對', '📖 從第一頁開始翻', 'red',
    lead('要找的資料在最後一格，前面每一格都**白看一次**。'),
    row(card('', 'n ＝ 1,000', 'red', num('1,000', '次')), card('', 'n ＝ 1,000,000', 'red', num('1,000,000', '次'))),
    code(LINEAR, 'linear：從頭看到尾', 'search.c'),
    pull('資料多一倍，時間也多一倍', '最壞情況要比對 n 次，所以是 O(n)'))
d.chapter('做法：每次丟掉一半', '📖 翻到中間，再決定往前或往後', 'teal',
    lead('陣列已經排序，看**中間那一格**就知道答案在哪一半。'),
    flow(card('① 看中間', '取 mid', 'teal', center=True), card('② 比大小', '和 key 比較', 'teal', center=True), card('③ 丟一半', '縮小 lo、hi', 'teal', center=True)),
    code(BINARY, 'binary：範圍每圈少一半', 'search.c'),
    cols(p('**為什麼不會漏掉？** 被丟掉的那一半，每一格都比 key 小，或都比 key 大。'), card('✗ 沒有排序', '丟掉的那一半可能就有答案', 'red'), card('✓ 已經排序', '丟掉的那一半一定沒有', 'green'), w='1.4fr 1fr 1fr'),
    PG,
    sec('比較：圈數差多少', 'green'),
    steps(card('循序搜尋', 'O(n)', 'red', num('1,000,000', '次')), card('二分搜尋', 'O(log n)', 'green', num(20, '次'))),
    cols(sub('使用前要確認') + checklist('資料**已經排序**', '可以用**編號直接跳到**某一格', '重複的 key 要回傳哪一個'),
         sub('範圍怎麼縮小') + layers(('第 1 次', '剩 500,000 筆'), ('第 2 次', '剩 250,000 筆'), ('第 20 次', '最多剩 1 筆'))),
    p('2 的 20 次方是 1,048,576，已經超過一百萬，所以**最多比對 20 次**。'),
    bars(('循序搜尋', '1,000,000', '每一格都要看'), ('二分搜尋', 20, '每次丟掉一半'), unit='次', best=1),
    table(['比較', '循序搜尋', '二分搜尋'], [['最壞時間', 'O(n)', 'O(log n)'], ['資料要先排序', '不用', '**必須**']], '30% 35% 35%'),
    aside('延伸：什麼時候不適合', '資料**常常插入、刪除**時，維持排序的代價可能比搜尋省下的時間更多，這時可以改用平衡樹或雜湊表。'))
d.chapter('延伸：找第一個位置', '📖 同一個字有好幾條，要翻到最前面那條', 'purple',
    prose('**為什麼要另外處理？** 資料裡有重複的 key 時，二分搜尋會停在其中任何一個。如果題目要的是第一個出現的位置，停下來的那一格不一定正確。',
          '**怎麼改？** 找到相同的 key 時先不回傳，把右邊界移到 mid 繼續往左找。範圍縮到剩一格時，留下的就是第一個大於等於 key 的位置。',
          '**代價是什麼？** 每次都要縮到剩一格才停，所以少了提早結束的機會，但最壞情況仍然是 O(log n)。',
          '**怎麼確認沒有錯？** 用全部相同、全部不同、key 比所有資料都小、key 比所有資料都大這四種陣列測試，邊界錯誤通常會出現在這裡。'),
    sub('什麼時候用得上'),
    points(('search', '查第一筆紀錄', '同一位顧客有很多筆訂單時，可以直接找到**最早的那一筆**。'),
           ('calculator', '算出現幾次', '找到第一個和最後一個位置，相減再加一就是**重複的次數**。'),
           ('=20 次', '比對次數不變', '一百萬筆資料最多比對 20 次，和一般的二分搜尋相同。')),
    sub('一次查詢的 40 ns 花在哪裡（示範數字）'),
    share(('讀記憶體', 28, 'purple'), ('比較大小', 8, 'blue'), ('更新範圍', 4, 'teal'), unit='ns', total=40),
    row(card('提早停', '一般二分搜尋', 'blue', num('1～20', '次')), card('縮到剩一格', '找第一個位置', 'purple', num('20', '次'))),
    sec('參考資料'),
    refs('[1] D. E. Knuth, *The Art of Computer Programming, Vol. 3: Sorting and Searching*, 2nd ed., Addison-Wesley, 1998.',
         '[2] T. H. Cormen et al., *Introduction to Algorithms*, 4th ed., MIT Press, 2022.'))

folder = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
sys.exit(0 if d.build(folder / 'demo.pdf', source=LINEAR + '\n' + BINARY, must_contain=LINEAR + '\n' + BINARY) else 1)
