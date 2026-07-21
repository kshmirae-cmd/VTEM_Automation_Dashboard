from flask import Flask, render_template, jsonify, request
import pandas as pd
import plotly.express as px
import schedule
import time
import threading
import os

app = Flask(__name__)

# Sample automation task
def sample_automation():
    print("VTEM 자동화 작업 실행 중...")
    # Add your automation logic here (API calls, scraping, etc.)

@app.route('/')
def dashboard():
    # Sample data
    df = pd.DataFrame({
        'Task': ['자동화1', '자동화2', '대시보드 업데이트'],
        'Status': ['Completed', 'Running', 'Pending'],
        'Time': ['2026-07-21', '2026-07-21', '2026-07-21']
    })
    
    fig = px.bar(df, x='Task', y='Status', title='VTEM 작업 상태')
    graph_html = fig.to_html(full_html=False)
    
    return render_template('index.html', graph=graph_html)

@app.route('/run_task', methods=['POST'])
def run_task():
    task_name = request.form.get('task')
    sample_automation()
    return jsonify({'status': 'success', 'message': f'{task_name} 실행 완료'})

if __name__ == '__main__':
    # Schedule automation
    schedule.every(10).minutes.do(sample_automation)
    
    def run_scheduler():
        while True:
            schedule.run_pending()
            time.sleep(1)
    
    scheduler_thread = threading.Thread(target=run_scheduler)
    scheduler_thread.daemon = True
    scheduler_thread.start()
    
    app.run(debug=True, host='0.0.0.0', port=5000)
