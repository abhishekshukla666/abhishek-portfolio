---
{
 "title": "Grid DP",
 "layout": "dsa-chapter",
 "chapterNum": "31",
 "hue": "coral",
 "lead": "Grid DP stores one answer per <b>cell</b>, built from the cells you could have come from: above and left for right/down moves, a small window for falling paths, three neighbours for squares. Fill in an order where those cells are ready, usually row by row, and roll the table down to <b>one row</b>. Two twists recur: go <b>backwards</b> when the answer is a requirement at the start (Dungeon Game), and add to the state when one cell isn't enough (two walkers, teleports used). <code>Heap&lt;T&gt;</code> is the struct from chapter 19.",
 "subtopics": [],
 "count": 14,
 "description": "Grid DP stores one answer per cell, built from the cells you could have come from: above and left for right/down moves, a small window for falling paths, t",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

