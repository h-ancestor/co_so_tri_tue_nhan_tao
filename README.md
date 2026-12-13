# Pac-Man Projects — Cơ sở trí tuệ nhân tạo

Repository này gồm phần cài đặt cho bốn project được giao trong môn Cơ sở trí tuệ nhân tạo. Mỗi project nằm trong thư mục riêng và có bộ khung, test cùng autograder đi kèm.

## Các project

| Thư mục | Nội dung | File triển khai chính |
| --- | --- | --- |
| `search/` | DFS, BFS, UCS, A*, bài toán Corners và Food | `search.py`, `searchAgents.py` |
| `multiagent/` | Reflex Agent, Minimax, Alpha-Beta, Expectimax và hàm đánh giá | `multiAgents.py` |
| `reinforcement/` | Value Iteration, Prioritized Sweeping, Q-learning | `valueIterationAgents.py`, `qlearningAgents.py`, `analysis.py` |
| `machinelearning/` | Perceptron, hồi quy, phân loại, CNN và attention | `models.py`, `train.py`, `losses.py` |

## Chạy autograder

Cài Python 3 trước. Project 5 cần thêm PyTorch, NumPy và Matplotlib. Chạy lệnh từ thư mục của project tương ứng:

```powershell
cd search
python -X utf8 autograder.py
```

Các project còn lại:

```powershell
cd ..\multiagent
python -X utf8 autograder.py

cd ..\reinforcement
python -X utf8 autograder.py

cd ..\machinelearning
python -X utf8 autograder.py --no-graphics
```

## Mê cung mở rộng của Project 1

Layout `extensionLargeMaze` có kích thước 61 × 41 ô. Script tạo layout dùng seed cố định; benchmark so sánh DFS, BFS, UCS và A* Manhattan trên `mediumMaze` và mê cung mở rộng, chạy 51 lần cho mỗi cấu hình và in kết quả dạng CSV.

Từ thư mục gốc repository:

```powershell
python search/generate_extension_layout.py
python search/extension_benchmark.py
```

Để chạy Pac-Man trên layout này, chuyển vào thư mục `search`:

```powershell
cd search
python pacman.py -l extensionLargeMaze -p SearchAgent -a fn=aStarSearch,heuristic=manhattanHeuristic -q
```

## Nguồn

Các project dựa trên bộ bài tập Pac-Man của [UC Berkeley CS 188](https://inst.eecs.berkeley.edu/~cs188/sp26/projects/). Mã khung, test và autograder được giữ trong từng thư mục project.
