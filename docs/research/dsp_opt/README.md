# Bit-exact DSP optimisation of the stock effects

HX Stomp 3.80.0, SHARC ADSP-21469. The aim was to lower the DSP load of every stock effect with no change to any output bit. The patch and how to apply it are in [tools/dsp_opt/](../../../tools/dsp_opt/README.md).

| File | What it holds |
|---|---|
| [MENU_BEFORE_AFTER.md](MENU_BEFORE_AFTER.md) | 731 menu models, stock against optimised: silence in, factory knobs |
| [DSP_COST_OPT.md](DSP_COST_OPT.md) | The same 731 with signal and knob extremes: worst case and the `dsp_cost` it implies |
| [opt_cost_summary.json](opt_cost_summary.json) | That table as data |

Build paths and tool names in the two tables are the working repository's. Those tools and images are not here.

## Results

Measured on an HX Stomp from RAM, on stock + rewrites + buffer move.

- **Silence, factory knobs (731 models):** median 17.4 % fewer cycles. Summed over the menu, 11.54M to 9.56M cycles a block.
- **Worst case with signal and knob extremes (the 263 models also measured on stock):** median 13.1 %. Amps 20.4 %, wah 22.1 %, filter 20.1 %, distortion 16.4 %, delay 10.2 %.
- **Empty preset:** about 1.5 points of DSP lighter (19.0 % to 17.5 % with the probe block), from the buffer move alone.
- **Cabs and IRs:** no gain of their own. They run on the FIR accelerator.

The stock and optimised worst-case runs were three weeks apart, and small models sit near the measurement noise (about 300 cycles).

## Where the cycles came from

1. **Data in the code's own memory block.** A DM access into the block the code runs from costs a cycle unless the same instruction also does a PM data access. A same-block DM + PM pair also costs a cycle. The hand-written kernels paid this constantly. The rewrites reach the same data through DAG2/PM paths that the chip does not charge for.
2. **Audio buffers in the kernels' block.** Moving the five heaps out of Block 0 helps every preset.
3. **Compiled C loops.** A few engines (the poly pitch engine, Dynamic and Non-Linear reverbs, the Feedbacker) contain compiler output. Rescheduling the same operations into multifunction instructions took roughly half the instructions.

## What a rewrite may and may not do

Allowed: the same float and integer operations on the same operands, in a different arrangement of instructions. That covers multifunction instructions, loop pipelining, fewer moves, and moving code or data to faster memory. `a*b = b*a` and `a+b = b+a` are exact.

Not allowed: re-association, merged constants not proven equal for every reachable operand, `a*b+a*c` to `a*(b+c)`, a different rounding mode, or reordered accumulation. Every memory word the stock code writes, and every register a caller reads afterwards, must stay the same.

## Chip behaviour measured on the ADSP-21469

These shaped the rewrites, and a simulator that ignores them can pass code the chip runs differently.

- Registers are 40-bit and memory words 32-bit. RND32 is clear in the audio call and set in worker threads. With RND32 set, operands are read as 32 bits.
- A change of BDCST1/9, CBUFEN, RND32 or TRUNC by `BIT SET/CLR`, `MODE1 =` or `POP STS` takes effect **one instruction late**. PEYEN acts at once. The target of a delayed branch sees the new mode.
- Pre-modify addressing does not wrap in a circular buffer.
- Code in DDR2 runs about four times slower than internal code.

## How each rewrite was proven

1. In a simulator with the chip's 40-bit registers and measured mode latencies, stock and new code ran on the same inputs: real and minimal trip counts, values over many decades, zeros, negatives, buffer wraps and the real tables.
2. On the chip itself, the stock routine and its rewrite ran from internal memory on generated inputs, and memory and register sums were compared: 47 + 4 ISA targets with 701 + 111 cases, and 16 VISA routines.

Limits and what remains unproven are listed in [tools/dsp_opt/README.md](../../../tools/dsp_opt/README.md#how-far-this-has-been-proven).
