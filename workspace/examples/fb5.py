"""Foundation lesson examples, topics 17-20. All arithmetic checked below."""
from fractions import Fraction as Fr
from decimal import Decimal as D, ROUND_HALF_UP

# 17 Area
assert 8 * D("4.5") == 36
assert 9 * 9 == 81 and 48 // 8 == 6
assert Fr(1, 2) * 10 * 6 == 30 and 9 * 4 == 36
assert Fr(1, 2) * (5 + 9) * 4 == 28
assert 10 * 8 - 4 * 3 == 68
assert 12 * 8 - 10 * 6 == 36

# 18 Angles
assert 180 - 125 == 55 and 360 - 100 - 140 == 120
assert 180 - 38 - 67 == 75 and 360 - 72 - 108 - 95 == 85
assert (180 - 40) / 2 == 70 and (180 - 100) / 2 == 40
assert 180 - 65 == 115
assert 360 / 6 == 60 and 180 - 150 == 30 and 360 / 30 == 12
x = 36; assert x + 2 * x + 3 * x + 4 * x == 360 and 4 * x == 144

# 19 FDP
assert Fr(3, 4) == D("0.75") and D("0.35") * 100 == 35 and Fr(30, 100) == Fr(3, 10)
assert Fr(1, 2) > D("0.4") and D("0.55") < Fr(3, 5)
assert Fr(3, 8) == D("0.375") and Fr(7, 20) * 100 == 35 and Fr(D("0.125")) == Fr(1, 8)
vals = {"3/4": Fr(3, 4), "0.7": Fr(7, 10), "72%": Fr(72, 100), "2/3": Fr(2, 3)}
assert sorted(vals, key=vals.get) == ["2/3", "0.7", "72%", "3/4"]
assert Fr(21, 25) * 100 == 84 and max(84, 83, 86) == 86
rest = 1 - Fr(2, 5) - Fr(35, 100); assert rest == Fr(1, 4) and 45 / rest == 180

# 20 Rounding
assert round(385, -1) in (380, 390) and 390 == 385 + 5  # 385 rounds up to 390 (half up)
assert int(D(385).quantize(D("1E1"), ROUND_HALF_UP)) == 390 and int(D(4699).quantize(D("1E2"), ROUND_HALF_UP)) == 4700 and int(D(12500).quantize(D("1E3"), ROUND_HALF_UP)) == 13000
assert D("8.5").quantize(D("1"), ROUND_HALF_UP) == 9 and D("3.46").quantize(D("0.1"), ROUND_HALF_UP) == D("3.5") and D("0.95").quantize(D("0.1"), ROUND_HALF_UP) == D("1.0")
assert int(D(7850).quantize(D("1E3"), ROUND_HALF_UP)) == 8000 and D("0.0472").quantize(D("0.01"), ROUND_HALF_UP) == D("0.05") and int(D(2867).quantize(D("1E2"), ROUND_HALF_UP)) == 2900
assert 50 * 3 == 150 and Fr(30 * 5) / Fr(1, 2) == 300
assert D("18") / D("2.5") == D("7.2") and 8 * D("2.5") - 18 == 2

T = {
 17: {"name": "Area",
  "ex": [
   {"level": "Good", "skill": "Area of a rectangle", "ws": "Q7–16",
    "q": ["A rectangle is 8 cm long and 4.5 cm wide.", "Work out its area."],
    "a": ["Area = length × width", "8 × 4.5", "!36 cm²"],
    "note": "Area units are squared: cm², not cm. 8 × 4.5 = 8 × 4 + 8 × 0.5 = 32 + 4."},
   {"level": "Good", "skill": "Working backwards from an area", "ws": "Q17–18",
    "q": ["(a) A square has an area of 81 cm². Find the length of one side.", "(b) A rectangle has an area of 48 cm² and a length of 8 cm. Find its width."],
    "a": ["(a) √81", "!9 cm", "(b) 48 ÷ 8", "!6 cm"],
    "note": "Undo the multiplication. For a square, the side is the square root of the area."},
   {"level": "Great", "skill": "Triangles and parallelograms", "ws": "Q19–25, 34–35",
    "q": ["Work out the area of", "(a) the triangle", "(b) the parallelogram"],
    "fig": "f17_tp", "alt": "Triangle with base 10 cm and perpendicular height 6 cm; parallelogram with base 9 cm and perpendicular height 4 cm",
    "a": ["(a) $\\dfrac{1}{2}$ × 10 × 6", "!30 cm²", "(b) base × perpendicular height", "!9 × 4 = 36 cm²"],
    "note": "Use the perpendicular height (at right angles to the base), not the sloping side."},
   {"level": "Great", "skill": "Area of a trapezium", "ws": "Q26–28, 36",
    "q": ["Work out the area of the trapezium.", "The formula is on the formula sheet."],
    "fig": "f17_trap", "alt": "Trapezium with parallel sides 5 cm and 9 cm and height 4 cm",
    "a": ["$\\dfrac{1}{2}(a + b)h$", "$\\dfrac{1}{2}$ × (5 + 9) × 4", "!28 cm²"],
    "note": "Add the two parallel sides, halve, then multiply by the height."},
   {"level": "Killer", "skill": "Compound shapes", "ws": "Q29–33",
    "q": ["Work out the area of this shape."],
    "fig": "f17_L", "alt": "L-shape: 10 cm by 8 cm rectangle with a 4 cm by 3 cm corner removed",
    "a": ["Whole rectangle: 10 × 8 = 80 cm²", "Missing corner: 4 × 3 = 12 cm²", "!80 − 12 = 68 cm²"],
    "note": "Either split into rectangles and add, or take the missing piece away from a big rectangle."},
   {"level": "Killer", "skill": "A path around a lawn", "ws": "Q46–49, 51",
    "q": ["A lawn is 10 m by 6 m.", "A path 1 m wide goes all the way round the outside of the lawn.", "Work out the area of the path."],
    "fig": "f17_path", "alt": "A 10 m by 6 m lawn with a 1 m path around it, making a 12 m by 8 m outer rectangle",
    "a": ["Outside: 12 × 8 = 96 m²", "Lawn: 10 × 6 = 60 m²", "!96 − 60 = 36 m²"],
    "note": "The path adds 1 m on both sides, so each length goes up by 2 m, not 1 m."}]},
 18: {"name": "Angles",
  "ex": [
   {"level": "Good", "skill": "Straight lines and points", "ws": "Q1–4, 9, 11, 16, 20–22",
    "q": ["Find the angles marked x and y."],
    "fig": "f18_lp", "alt": "Angles on a straight line: 125 degrees and x. Angles at a point: 100 degrees, 140 degrees and y",
    "a": ["Angles on a straight line add to 180°", "!x = 180° − 125° = 55°", "Angles at a point add to 360°", "!y = 360° − 100° − 140° = 120°"],
    "note": "Learn the two totals: 180° on a straight line and 360° around a point."},
   {"level": "Good", "skill": "Triangles and quadrilaterals", "ws": "Q5–8, 10, 15, 18–19, 23–24",
    "q": ["(a) Two angles in a triangle are 38° and 67°. Find the third angle.", "(b) A quadrilateral has angles 72°, 108°, 95° and x. Find x."],
    "a": ["(a) Angles in a triangle add to 180°", "!180° − 38° − 67° = 75°", "(b) Angles in a quadrilateral add to 360°", "!x = 85°"],
    "note": "Triangle: 180°. Quadrilateral: 360°. Add what you know, then take it away from the total."},
   {"level": "Great", "skill": "Isosceles triangles", "ws": "Q29–30, 35, 50",
    "q": ["(a) An isosceles triangle has a top angle of 40°. Find each base angle.", "(b) An isosceles triangle has one angle of 100°. Find the other two angles."],
    "a": ["(a) 180° − 40° = 140°, shared equally", "!70° and 70°", "(b) 100° must be the top angle", "!40° and 40°"],
    "note": "The two base angles are equal. A triangle can't have two angles of 100°, so 100° is the odd one."},
   {"level": "Great", "skill": "Parallel lines, with reasons", "ws": "Q25–28",
    "q": ["Find the angles p and q.", "Give a reason for each answer."],
    "fig": "f18_par", "alt": "Two parallel lines crossed by a transversal. Angle 65 degrees at the top crossing; p alternate to it at the bottom crossing; q next to p on the straight line",
    "a": ["!p = 65°", "Alternate angles are equal", "!q = 180° − 65° = 115°", "Angles on a straight line add to 180°"],
    "note": "Alternate angles make a Z shape. Every answer needs a reason written in words."},
   {"level": "Killer", "skill": "Regular polygons", "ws": "Q37–40, 46",
    "q": ["(a) Find each exterior angle of a regular hexagon.", "(b) Each interior angle of a regular polygon is 150°. How many sides does it have?"],
    "a": ["(a) 360° ÷ 6", "!60°", "(b) Exterior angle = 180° − 150° = 30°", "!360° ÷ 30° = 12 sides"],
    "note": "Exterior angles of any polygon add to 360°. Interior + exterior = 180°."},
   {"level": "Killer", "skill": "Algebra with angles", "ws": "Q34, 36, 42–43",
    "q": ["The angles of a quadrilateral are x, 2x, 3x and 4x.", "Work out the size of the largest angle."],
    "a": ["x + 2x + 3x + 4x = 360°", "10x = 360°, so x = 36°", "!Largest = 4x = 144°"],
    "note": "Use the angle total to make an equation. The question wants the largest angle, not x."}]},
 19: {"name": "Fractions, decimals & percentages",
  "ex": [
   {"level": "Good", "skill": "The common conversions", "ws": "Q1–26",
    "q": ["(a) Write $\\dfrac{3}{4}$ as a decimal.", "(b) Write 0.35 as a percentage.", "(c) Write 30% as a fraction in its simplest form."],
    "a": ["!(a) 0.75", "(b) × 100", "!35%", "(c) $\\dfrac{30}{100}$", "!$\\dfrac{3}{10}$"],
    "note": "Decimal to percentage: × 100. Percentage to fraction: put it over 100 and simplify."},
   {"level": "Good", "skill": "Comparing", "ws": "Q27–30",
    "q": ["(a) Which is bigger: 0.4 or $\\dfrac{1}{2}$?", "(b) Which is smaller: $\\dfrac{3}{5}$ or 55%?"],
    "a": ["(a) $\\dfrac{1}{2}$ = 0.5", "!$\\dfrac{1}{2}$ is bigger", "(b) $\\dfrac{3}{5}$ = 60%", "!55% is smaller"],
    "note": "Change both into the same form, then compare."},
   {"level": "Great", "skill": "Harder conversions", "ws": "Q31–43",
    "q": ["(a) Write $\\dfrac{3}{8}$ as a decimal.", "(b) Write $\\dfrac{7}{20}$ as a percentage.", "(c) Write 0.125 as a fraction."],
    "a": ["!(a) 3 ÷ 8 = 0.375", "(b) $\\dfrac{7}{20} = \\dfrac{35}{100}$", "!35%", "!(c) $\\dfrac{125}{1000} = \\dfrac{1}{8}$"],
    "note": "If the denominator goes into 100, scale up. Otherwise divide the top by the bottom."},
   {"level": "Great", "skill": "Ordering a mix", "ws": "Q45–50",
    "q": ["Put these in order, smallest first.", "$\\dfrac{3}{4}$     0.7     72%     $\\dfrac{2}{3}$"],
    "a": ["As decimals: 0.75, 0.7, 0.72, 0.666...", "!$\\dfrac{2}{3}$, 0.7, 72%, $\\dfrac{3}{4}$"],
    "note": "Change everything to decimals, order them, then write the answer in the original forms."},
   {"level": "Killer", "skill": "Who did best?", "ws": "Q51–52, 58",
    "q": ["In a test, Jo scores $\\dfrac{21}{25}$, Ali scores 83% and Sam scores 0.86.", "Who did best? Show your working."],
    "a": ["Jo: $\\dfrac{21}{25} = \\dfrac{84}{100}$ = 84%", "Sam: 0.86 = 86%", "!Sam did best"],
    "note": "Turn them all into percentages. Show every conversion, then give a conclusion."},
   {"level": "Killer", "skill": "Finding the whole", "ws": "Q53, 56",
    "q": ["In a survey, $\\dfrac{2}{5}$ of the people like tea and 0.35 like coffee.", "The other 45 people like neither.", "How many people were surveyed?"],
    "a": ["Tea + coffee: 0.4 + 0.35 = 0.75", "Neither: 1 − 0.75 = 0.25", "0.25 of the total is 45", "!45 × 4 = 180 people"],
    "note": "Find what fraction the 45 people are, then scale up to the whole."}]},
 20: {"name": "Rounding, estimating & error intervals",
  "ex": [
   {"level": "Good", "skill": "Rounding to 10, 100 and 1000", "ws": "Q1–12",
    "q": ["Round", "(a) 385 to the nearest 10", "(b) 4699 to the nearest 100", "(c) 12 500 to the nearest 1000"],
    "a": ["(a) 385 is halfway: round up", "!390", "!(b) 4700", "!(c) 13 000"],
    "note": "Look at the next digit: 5 or more rounds up. Keep the number the right size: 4699 is about 4700, not 47."},
   {"level": "Good", "skill": "Whole numbers and 1 decimal place", "ws": "Q13–24",
    "q": ["Round", "(a) 8.5 to the nearest whole number", "(b) 3.46 to 1 decimal place", "(c) 0.95 to 1 decimal place"],
    "a": ["!(a) 9", "!(b) 3.5", "(c) The 9 rounds up to 10 tenths", "!1.0"],
    "note": "Write 1.0, not 1: the zero shows it is correct to 1 decimal place."},
   {"level": "Great", "skill": "Significant figures", "ws": "Q29–38",
    "q": ["Round", "(a) 7850 to 1 significant figure", "(b) 0.0472 to 1 significant figure", "(c) 2867 to 2 significant figures"],
    "a": ["!(a) 8000", "(b) The first non-zero digit is the 4", "!0.05", "!(c) 2900"],
    "note": "Start counting at the first non-zero digit. Fill with zeros to keep the size of the number."},
   {"level": "Great", "skill": "Estimating", "ws": "Q40–44",
    "q": ["Estimate the value of", "(a) 48.7 × 3.1", "(b) $\\dfrac{31.6 \\times 4.9}{0.52}$"],
    "a": ["(a) 50 × 3", "!150", "(b) $\\dfrac{30 \\times 5}{0.5} = \\dfrac{150}{0.5}$", "!300"],
    "note": "Round every number to 1 significant figure first. Dividing by 0.5 is the same as doubling."},
   {"level": "Killer", "skill": "Error intervals", "ws": "Q45–51, 60–61, 63",
    "q": ["(a) n rounded to the nearest 10 is 70. Write the error interval for n.", "(b) x rounded to 1 decimal place is 4.3. Write the error interval for x."],
    "a": ["(a) Half of 10 is 5 either side", "!65 ≤ n < 75", "(b) Half of 0.1 is 0.05 either side", "!4.25 ≤ x < 4.35"],
    "note": "Go half a unit down and half a unit up. Use ≤ at the bottom and < at the top."},
   {"level": "Killer", "skill": "Rounding in context", "ws": "Q53–54, 56",
    "q": ["Paint is sold in 2.5 litre tins.", "Lee needs 18 litres of paint.", "(a) How many tins must he buy?", "(b) How much paint will be left over?"],
    "a": ["(a) 18 ÷ 2.5 = 7.2", "7 tins is not enough", "!8 tins", "(b) 8 × 2.5 = 20 litres", "!20 − 18 = 2 litres"],
    "note": "In context, think about what makes sense: here 7.2 rounds up, because 7 tins would be too few."}]},
}
