from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# メモリ上に観戦データを保存（簡易データベース代わり）
matches = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        date = request.form.get('date')
        opponent = request.form.get('opponent')
        result = request.form.get('result')
        memo = request.form.get('memo')
        
        if date and opponent and result:
            matches.append({
                'date': date,
                'opponent': opponent,
                'result': result,
                'memo': memo
            })
        return redirect(url_for('index'))
    
    # 統計情報の計算
    total = len(matches)
    wins = sum(1 for m in matches if m['result'] == 'win')
    losses = sum(1 for m in matches if m['result'] == 'lose')
    draws = sum(1 for m in matches if m['result'] == 'draw')
    
    decided_games = wins + losses
    win_rate = (wins / decided_games * 100) if decided_games > 0 else 0.0
    
    return render_template(
        'index.html', 
        matches=matches, 
        total=total, 
        wins=wins, 
        losses=losses, 
        draws=draws, 
        win_rate=round(win_rate, 1)
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)