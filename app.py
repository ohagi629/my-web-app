from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# メモを保存するリスト
todos = ["レポート提出", "課題の動作確認"]

HTML = """
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>シンプルToDoアプリ</title>
    <style>
        body { font-family: sans-serif; max-width: 500px; margin: 40px auto; padding: 0 20px; background: #f4f6f9; }
        .card { background: white; padding: 24px; border-radius: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
        h1 { font-size: 22px; margin-top: 0; color: #333; }
        form { display: flex; gap: 8px; margin-bottom: 20px; }
        input[type="text"] { flex: 1; padding: 10px; border: 1px solid #ccc; border-radius: 6px; font-size: 16px; }
        button { padding: 10px 16px; background: #007bff; color: white; border: none; border-radius: 6px; cursor: pointer; font-size: 14px; }
        button:hover { background: #0056b3; }
        ul { list-style: none; padding: 0; margin: 0; }
        li { display: flex; justify-content: space-between; align-items: center; padding: 10px 0; border-bottom: 1px solid #eee; }
        .del-btn { background: #dc3545; padding: 6px 10px; font-size: 12px; }
        .del-btn:hover { background: #a71d2a; }
    </style>
</head>
<body>
    <div class="card">
        <h1>タスク管理アプリ</h1>
        <form action="/add" method="post">
            <input type="text" name="task" placeholder="新しいタスクを入力..." required>
            <button type="submit">追加</button>
        </form>
        <ul>
            {% for todo in todos %}
            <li>
                <span>{{ todo }}</span>
                <form action="/delete/{{ loop.index0 }}" method="post" style="margin:0;">
                    <button type="submit" class="del-btn">削除</button>
                </form>
            </li>
            {% endfor %}
        </ul>
    </div>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML, todos=todos)

@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("task")
    if task:
        todos.append(task)
    return redirect(url_for("index"))

@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):
    if 0 <= index < len(todos):
        todos.pop(index)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
