# Lab 08 notes

## In class

- POMM arrow direction and the signs that support it
- How I checked the station location match
- CAND's missing comparison date and how the map shows it

## Homework

### D. Fault trace

- What could appear if I plotted all fault rows as one line
- Two stations near the fault, their signed offsets, and how their directions compare
Single plt.plot() call. saf_trace.csv holds many separate segments, each with its own segment_id and a vertex_index for the order of its points. A single plt.plot(east_km, north_km) call would draw one line through every row in file order. It would join the last point of one segment to the first point of the next, so straight lines would appear that aren't part of the fault. If the rows weren't sorted by vertex_index, the line could also zigzag back and forth. Drawing each segment separately, sorted by vertex_index, avoids both problems.

### E. Date arguments

- One error I got from a date test and what caused it
First i forgot to import datetime, then i wrote the commands for E main() under the B section which caused it to not work as return args closed a function before and the text was between to defined functions and was ignored after i moved the parse funcrion up it worked finally 

### F. Compare the runs

| Run | Usable offsets | POMM East (mm) | POMM North (mm) | CAND status |
|---|---:|---:|---:|---|
| Standard |13 |-37.706	|+10.535 |comparison unavailable |
| Later | 14|-50.581|+23.194 |ok (+34.200 E, -50.737 N) |

- Change in POMM's signed offsets and what happened to the arrow length
- Which CAND observations explain its status in each run
- Extra period of motion included in the later comparison

East changed by -12.875 mm, so POMM moved further west. North changed by +12.659 mm, so it moved further north. The arrow got longer, from about 39.1 mm to 55.6 mm (+16.5 mm).

 In the standard run, CAND is unavailable most likely because CAND.csv has no observation on 2004-09-29. In the later run it works because there are observations on both 2004-09-27 and 2004-10-04. Check which date is missing with the grep command from my last message, and write that date in your notes.

The later comparison adds the five days from 29 September to 4 October. That period includes the continued motion after the 28 September earthquake.