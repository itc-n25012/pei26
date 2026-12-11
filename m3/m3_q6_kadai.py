student_id = input('学籍番号:')
score = int(input('点数:'))
absence_count = int(input('欠席回数:'))
assign_sub = input('課題を提出しましたか(y/n):')

test_result = '合格' if score >= 60 else '不合格'
attend_result = '出席OK' if absence_count <= 3 else '出席不足'
assign_sub_result = '提出済み' if assign_sub == 'y' else '未提出'

print(f'学籍番号{student_id}のテスト結果は{test_result}、出席状況は{attend_result}、レポートは{assign_sub_result}です。')

