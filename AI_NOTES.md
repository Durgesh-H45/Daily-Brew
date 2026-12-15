3 places where the AI got something wrong or sub-optimal:-

(1) UTF-8 Bug / baseline.py :- This bug was in the given starter code baselin.py, i initially gave the pdf to the AI for better understading and when i asked it to explain the code, it pointed out the bug.But when i started the project AI ignored the bug, so i fixed it.
(i) Output encoding is platform-dependent. The JSON writer uses ensure_ascii=False without specifying UTF-8, so some responses can fail to save on Windows.
(ii) Paths depend on the working directory. Running part-b/baseline.py from the repo root fails to find eval/questions.txt. A direct call to answer() from the same directory silently sends an empty knowledge base. I verified that the loader found 0 files from the repo root and 17 from part-b.

(2) Navbar was hiding inside the home section and was cluttering in mobile view, then i asked AI to fix it.

(3) The h1 was oversized and timer for carousel to change was less, so i fixed it myself.


Decision against AI :- 

The first skill draft had a 5-agent swarm and 9-module src/ tree, so i narrowed it down to app/ + single-strategy BM25 retrieval (rank-bm25).