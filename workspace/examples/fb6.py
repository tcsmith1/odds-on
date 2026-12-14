"""Foundation lesson examples, topics 21-23. All arithmetic checked below."""
from fractions import Fraction as Fr
from decimal import Decimal as D

# 21 Proportion
assert 20 // 5 * 3 == 12 and D(2) / 8 * 12 == 3
assert 50 * D("1.20") == 60 and 36 / D("1.20") == 30
assert Fr(150, 12) * 18 == 225 and Fr(300, 12) * 30 == 750
assert 3 * 8 == 24 and 24 // 4 == 6
assert 80 / D("1.25") == 64 and 72 - 64 == 8
assert Fr(1000, 300) * 4 > 10 and Fr(5, 2) * 4 == 10 and Fr(300, 4) * 10 == 750

# 22 Averages
v = [2, 7, 4, 7, 10]; s = sorted(v)
assert max(set(v), key=v.count) == 7 and s[2] == 7 and Fr(sum(v), 5) == 6 and max(v) - min(v) == 8
v = sorted([6, 1, 8, 3, 2, 4]); assert Fr(v[2] + v[3], 2) == Fr(7, 2) and max(v) - min(v) == 7
goals, freq = [0, 1, 2, 3, 4], [4, 6, 5, 3, 2]
assert sum(freq) == 20 and goals[freq.index(max(freq))] == 1 and sum(g * f for g, f in zip(goals, freq)) == 33 and Fr(33, 20) == D("1.65")
assert 4 * 8 - (5 + 9 + 11) == 7
assert 75 * 5 - 72 * 4 == 87
a = 6; assert sorted([a, 9, a + 9])[1] == 9 and a + 9 + a + 9 == 30 and (a + 9) - a == 9

# 23 Sharing in a ratio
assert 80 // 8 == 10 and (30, 50) == (3 * 10, 5 * 10)
assert 15 // 3 * 2 == 10
assert 150 // 10 == 15 and (2 * 15, 3 * 15, 5 * 15) == (30, 45, 75)
assert 24 // 2 == 12 and 3 * 12 == 36
assert 240 // 6 == 40 and 3 * 40 == 120
k = 3; assert 2 * k + 9 == 5 * k and 5 * k == 15

T = {
 21: {"name": "Proportion, recipes & exchange rates",
  "ex": [
   {"level": "Good", "skill": "Find one, then scale", "ws": "Q1–8, 15–18, 20",
    "q": ["(a) 5 books cost £20. Work out the cost of 3 books.", "(b) 8 pencils cost £2. Work out the cost of 12 pencils."],
    "a": ["(a) 1 book: £20 ÷ 5 = £4", "!3 books: £12", "(b) 1 pencil: 200p ÷ 8 = 25p", "!12 pencils: £3"],
    "note": "Find the cost of one first (the unitary method), then multiply."},
   {"level": "Good", "skill": "Exchange rates", "ws": "Q9–12, 19",
    "q": ["£1 = €1.20", "(a) Change £50 to euros.", "(b) Change €36 to pounds."],
    "a": ["(a) 50 × 1.20", "!€60", "(b) 36 ÷ 1.20", "!£30"],
    "note": "Pounds to euros: multiply by the rate. Euros to pounds: divide. Check: you get more euros than pounds."},
   {"level": "Great", "skill": "Scaling a recipe", "ws": "Q21–24, 33, 39",
    "q": ["A recipe makes 12 pancakes.", "(a) How much flour is needed for 18 pancakes?", "(b) How much milk is needed for 30 pancakes?"],
    "table": [["Pancakes: makes 12", ""], ["Flour", "150 g"], ["Milk", "300 ml"], ["Eggs", "2"]],
    "a": ["(a) 18 is 12 × 1.5", "!150 × 1.5 = 225 g", "(b) 30 ÷ 12 = 2.5", "!300 × 2.5 = 750 ml"],
    "note": "Find the scale factor (new amount ÷ recipe amount), then multiply every ingredient by it."},
   {"level": "Great", "skill": "Inverse proportion", "ws": "Q35, 43–46, 48",
    "q": ["3 painters take 8 hours to paint a hall.", "How long would 4 painters take, working at the same rate?"],
    "a": ["Total work: 3 × 8 = 24 painter-hours", "24 ÷ 4", "!6 hours"],
    "note": "More painters means less time. Work out the total, then share it out."},
   {"level": "Killer", "skill": "Comparing prices in two currencies", "ws": "Q49, 52, 58",
    "q": ["Trainers cost £72 in the UK and €80 in France.", "£1 = €1.25", "Where are they cheaper, and by how much in pounds?"],
    "a": ["France: €80 ÷ 1.25 = £64", "UK: £72", "!Cheaper in France, by £8"],
    "note": "Change both prices into the same currency before comparing."},
   {"level": "Killer", "skill": "Which ingredient runs out first?", "ws": "Q42, 51, 60",
    "q": ["A recipe for 4 people needs 300 g of flour and 2 eggs.", "Mo has 1 kg of flour and 5 eggs.", "What is the greatest number of people he can make it for?"],
    "a": ["Flour: 1000 ÷ 300 = 3.3 batches", "Eggs: 5 ÷ 2 = 2.5 batches", "The eggs run out first", "!2.5 × 4 = 10 people"],
    "note": "Check each ingredient separately. The one that runs out first decides the answer."}]},
 22: {"name": "Averages & range",
  "ex": [
   {"level": "Good", "skill": "Mean, median, mode and range", "ws": "Q1–12, 16–23",
    "q": ["For the numbers 2, 7, 4, 7, 10, find the", "(a) mode    (b) median", "(c) mean    (d) range"],
    "a": ["In order: 2, 4, 7, 7, 10", "!(a) 7    (b) 7", "(c) 30 ÷ 5", "!6", "!(d) 10 − 2 = 8"],
    "note": "Always put the numbers in order first. Mean = total ÷ how many. Range = biggest − smallest."},
   {"level": "Good", "skill": "Median of an even number of values", "ws": "Q10, 13, 33",
    "q": ["Find the median and the range of", "6, 1, 8, 3, 2, 4"],
    "a": ["In order: 1, 2, 3, 4, 6, 8", "Middle pair: 3 and 4", "!Median = 3.5", "!Range = 8 − 1 = 7"],
    "note": "With an even number of values there are two middle numbers. The median is halfway between them."},
   {"level": "Great", "skill": "Averages from a frequency table", "ws": "Q24–29",
    "q": ["The table shows the goals scored in 20 matches.", "(a) Write down the mode.", "(b) Work out the mean number of goals."],
    "table": [["Goals", "0", "1", "2", "3", "4"], ["Frequency", "4", "6", "5", "3", "2"]],
    "a": ["!(a) 1 goal", "(b) Total: 0 + 6 + 10 + 9 + 8 = 33", "33 ÷ 20", "!1.65 goals"],
    "note": "The mode is the value with the highest frequency, not the frequency. Total = goals × frequency, added up."},
   {"level": "Great", "skill": "A missing value", "ws": "Q30–32",
    "q": ["Four numbers have a mean of 8.", "Three of the numbers are 5, 9 and 11.", "Find the fourth number."],
    "a": ["Total of all four: 4 × 8 = 32", "Three numbers: 5 + 9 + 11 = 25", "!32 − 25 = 7"],
    "note": "Mean × how many = total. That's the key step for most missing-value questions."},
   {"level": "Killer", "skill": "What score is needed?", "ws": "Q40, 43",
    "q": ["Ali's mean score in 4 tests is 72.", "What must he score in the 5th test to make his mean 75?"],
    "a": ["4 tests: 4 × 72 = 288", "5 tests: 5 × 75 = 375", "!375 − 288 = 87"],
    "note": "Work with totals, not means. The difference between the totals is the new score."},
   {"level": "Killer", "skill": "Find the numbers", "ws": "Q41, 48",
    "q": ["Three whole numbers have a mean of 10, a median of 9 and a range of 9.", "Find the three numbers."],
    "a": ["Total = 3 × 10 = 30, middle number = 9", "Smallest a, largest a + 9", "a + 9 + a + 9 = 30, so a = 6", "!6, 9, 15"],
    "note": "Turn each fact into something you can use, then check all three: mean, median and range."}]},
 23: {"name": "Sharing in a ratio",
  "ex": [
   {"level": "Good", "skill": "Sharing an amount", "ws": "Q1–12",
    "q": ["Share £80 in the ratio 3 : 5."],
    "a": ["3 + 5 = 8 parts", "1 part = £80 ÷ 8 = £10", "!£30 and £50"],
    "note": "Add the parts, find one part, then multiply. Check: £30 + £50 = £80."},
   {"level": "Good", "skill": "One part is given", "ws": "Q13–20",
    "q": ["Boys : girls = 3 : 2", "There are 15 boys.", "How many girls are there?"],
    "a": ["3 parts = 15, so 1 part = 5", "!Girls = 2 × 5 = 10"],
    "note": "Here you know one share, not the total. Don't add the parts: find what 1 part is worth."},
   {"level": "Great", "skill": "Three-part ratios", "ws": "Q22, 26, 31",
    "q": ["Share £150 in the ratio 2 : 3 : 5."],
    "a": ["2 + 3 + 5 = 10 parts", "1 part = £15", "!£30, £45 and £75"],
    "note": "Exactly the same method with three parts."},
   {"level": "Great", "skill": "Using the difference", "ws": "Q27, 33, 36",
    "q": ["Amy and Ben share some money in the ratio 3 : 5.", "Ben gets £24 more than Amy.", "How much does Amy get?"],
    "a": ["Difference: 5 − 3 = 2 parts", "2 parts = £24, so 1 part = £12", "!Amy gets 3 × £12 = £36"],
    "note": "The difference between the shares is a number of parts too."},
   {"level": "Killer", "skill": "Writing the ratio first", "ws": "Q37, 44",
    "q": ["Ann, Bob and Cal share £240.", "Ann gets twice as much as Bob.", "Cal gets three times as much as Bob.", "How much does Cal get?"],
    "a": ["Ann : Bob : Cal = 2 : 1 : 3", "6 parts, so 1 part = £40", "!Cal gets 3 × £40 = £120"],
    "note": "Give the person everyone is compared with 1 part. Then write the ratio."},
   {"level": "Killer", "skill": "When the ratio changes", "ws": "Q38, 39",
    "q": ["In a bag, red : blue = 2 : 5.", "9 more red counters are added. Now red : blue = 1 : 1.", "How many blue counters are there?"],
    "a": ["Red = 2k, blue = 5k", "2k + 9 = 5k, so 3k = 9 and k = 3", "!Blue = 5 × 3 = 15"],
    "note": "The blue counters don't change. Use the new ratio to make an equation."}]},
}
