---
{
 "title": "Grid DP",
 "layout": "dsa-chapter",
 "chapterNum": "31",
 "hue": "coral",
 "lead": "Grid DP stores one answer per <b>cell</b>, built from the cells you could have come from: above and left for right/down moves, a small window for falling paths, three neighbours for squares. Fill in an order where those cells are ready, usually row by row, and roll the table down to <b>one row</b>. Two twists recur: go <b>backwards</b> when the answer is a requirement at the start (Dungeon Game), and add to the state when one cell isn't enough (two walkers, teleports used). <code>Heap&lt;T&gt;</code> is the struct from chapter 19.",
 "subtopics": [
  {
   "name": "Grid DP at a glance",
   "id": "grid-dp-at-a-glance",
   "count": 14
  }
 ],
 "count": 14,
 "description": "Grid DP stores one answer per cell, built from the cells you could have come from: above and left for right/down moves, a small window for falling paths, t",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Grid DP at a glance" id="grid-dp-at-a-glance" ids="pascals-triangle,unique-paths,unique-paths-ii,minimum-path-sum,triangle,minimum-falling-path-sum,maximal-square,count-square-submatrices-with-all-ones,paint-house,maximum-number-of-points-with-cost,dungeon-game,longest-increasing-path-in-a-matrix,cherry-pickup,minimum-cost-path-with-teleportations" >}}
<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Problem shape</th><th>Cell comes from</th><th>Order / trick</th></tr></thead><tbody><tr><td>Count or cost of right/down paths</td><td>up, left</td><td>row by row; one row</td></tr><tr><td>Triangle / falling path</td><td>2–3 cells below or above</td><td>bottom-up or rolling row</td></tr><tr><td>All-1 squares</td><td>up, left, diagonal</td><td>1 + min; sum to count</td></tr><tr><td>Row choices with a rule</td><td>previous row</td><td>per-choice totals; left/right sweeps</td></tr><tr><td>Minimum starting health</td><td>down, right</td><td>fill backwards from the goal</td></tr><tr><td>Increasing path, 4 directions</td><td>larger neighbours</td><td>memo DFS / topological layers</td></tr><tr><td>Two paths or k jumps</td><td>extra state</td><td>(step, r1, r2) or one layer per jump</td></tr></tbody></table></div>
<p class="dsa-note">Pad the table with an extra row or column (0 or ∞) so edge cells need no special case. When rolling to one row, the old value is "up", the just-written neighbour is "left", and the diagonal must be saved before overwriting.</p>
{{< /pattern >}}
