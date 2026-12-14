import sys; sys.path.insert(0, "/home/claude/ucheck")
from qh import fr, rt
F = "file:///home/claude/blurt/fig/"
META = {"tier": "Higher", "title": "Best of the rest blurt", "css": ".ans{font-size:11px;line-height:1.36;padding:6px 9px;margin-bottom:7px} .ans h4{font-size:12px}", "file": "Higher-Blurt-Best-of-the-rest",
        "note": "<span class='flag'>COVER YOURSELF</span> These topics are outside the 51 ranked topics, but on most papers at least one of them comes up."}
def cell(n): return fr(rt(str(n)), 2)
EX = ('<table class="ex big"><tr><td class="h"></td>' + "".join(f'<td class="h">{a}°</td>' for a in (0, 30, 45, 60, 90)) + '</tr>'
      '<tr><td class="h">sin</td>' + "".join(f"<td>{cell(n)}</td>" for n in (0, 1, 2, 3, 4)) + '</tr>'
      '<tr><td class="h">cos</td>' + "".join(f"<td>{cell(n)}</td>" for n in (4, 3, 2, 1, 0)) + '</tr></table>'
      '<ul><li>The roots count <b>up 0 → 4</b> for sin and <b>down 4 → 0</b> for cos, all over 2.</li>'
      '<li>Simplify: ' + rt(0) + ' = 0, ' + rt(1) + ' = 1, ' + rt(4) + ' = 2. So sin 30° = ' + fr(1, 2) + ', sin 90° = 1, cos 60° = ' + fr(1, 2) + '.</li>'
      '<li><b>tan θ = ' + fr("sin θ", "cos θ") + '</b>. So tan 0° = 0, tan 30° = ' + fr(1, rt(3)) + ' = ' + fr(rt(3), 3) + ', tan 45° = 1, tan 60° = ' + rt(3) + ', tan 90° is undefined.</li></ul>')
ITEMS = [
 ("Trig graphs", "Sketch y = sin x, y = cos x and y = tan x for 0° to 360°. Mark where each crosses the axes and its highest and lowest values.",
  f'<div style="display:flex;gap:4px;align-items:flex-end"><img src="{F}sincos.png" style="width:52%"><img src="{F}tan2.png" style="width:35%"></div>'
  '<ul><li>sin and cos stay between −1 and 1 and repeat every 360°.</li><li>tan repeats every 180° and has no value at 90° and 270°.</li>'
  '<li>Symmetry finds the second answer: sin x = sin(180° − x), cos x = cos(360° − x).</li></ul>'),
 ("Bearings", "Write the three rules for a bearing. How do you find a back bearing?",
  '<ul><li>Measure from <b>North</b>.</li><li>Measure <b>clockwise</b>.</li><li>Write it with <b>three figures</b>: 45° is written 045°.</li>'
  '<li>Back bearing: add 180° (or subtract 180° if over 180°).</li><li>Draw a North line at every point. North lines are parallel, so use alternate and co-interior angles.</li></ul>'),
 ("Loci and constructions", "Describe the four loci. Which construction goes with each? What must you leave on your drawing?",
  '<ul><li>Equal distance from <b>two points</b>: perpendicular bisector of the line joining them.</li><li>Equal distance from <b>two lines</b>: angle bisector.</li>'
  '<li>Fixed distance from a <b>point</b>: a circle.</li><li>Fixed distance from a <b>line</b>: two parallel lines with semicircle ends.</li>'
  '<li>Leave your compass arcs showing.</li></ul>'),
 ("Iteration", "How do you use an iterative formula? How do you show a solution lies between two values?",
  '<ul><li>Put x<sub>0</sub> into the formula to get x<sub>1</sub>, then put x<sub>1</sub> in to get x<sub>2</sub>, and so on. Use the ANS key.</li>'
  '<li>To show a root lies between a and b: substitute both into the equation (all on one side, = 0). A <b>sign change</b> means a root is between them.</li></ul>'),
 ("Quadratic inequalities", "What is the method? How do you know if the answer is 'between' or 'outside'?",
  '<ul><li>Solve = 0 for the critical values, then sketch the ∪ shape through them.</li>'
  '<li><b>&lt; 0</b>: below the axis, <b>between</b> the roots: a &lt; x &lt; b.</li><li><b>&gt; 0</b>: above the axis, <b>outside</b>: x &lt; a or x &gt; b.</li></ul>'),
 ("Parts of a circle", "Name the parts of a circle.",
  '<ul><li>Chord (line across), tangent (touches once), arc, sector (slice), segment (cut off by a chord).</li>'
  '</ul>'),
 ("Graphical inequalities", "How do you show a region for inequalities like y &lt; 2x + 1 on a graph?",
  '<ul><li>Regions: dashed line for &lt; or &gt;, solid line for ≤ or ≥. Test a point such as (0, 0) to choose the side, then label the region R.</li></ul>'),
 ("Scatter graphs and time series", "Name the types of correlation. How do you use a line of best fit? What do you look for in a time series?",
  '<ul><li>Positive, negative, none. Correlation does not mean one causes the other.</li>'
  '<li>Line of best fit: straight, through the middle, ignore outliers. Only estimate inside the data range (interpolation).</li>'
  '<li>Time series: describe the trend and any repeating (seasonal) pattern.</li></ul>'),
 ("Sampling", "What makes a sample fair? What is a random sample?",
  '<ul><li>Random: everyone has an equal chance of being chosen. A bigger sample gives a more reliable result.</li>'
  '<li>Biased: some groups are more likely to be chosen (only asking one class, one time, one place).</li>'
  '<li>Estimate a population: the proportion in the sample × the population.</li></ul>'),
 ("Plans, elevations and scale drawings", "What are a plan and an elevation? How do you use a scale like 1 : 25 000?",
  '<ul><li>Plan: from above. Front and side elevations: from the front and side.</li>'
  '<li>1 : 25 000 means 1 cm on the map is 25 000 cm (250 m) in real life. Convert units at the end.</li></ul>'),
]

exec(open("/home/claude/blurt/upg_hr.py").read())
