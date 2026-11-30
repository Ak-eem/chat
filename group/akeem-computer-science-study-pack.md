# Running Computer Science Study Pack

This is a running revision pack. Subjects are added in the agreed fixed order; this first entry covers **Introduction to Computer Science**. It is general first-year revision material, not a claim about any institution-specific syllabus or assessment.

## 1. Introduction to Computer Science

### What computer science is
**Computer science** studies computation: how information is represented, processed, stored, communicated and used to solve problems. It includes algorithms, programming, data, computer architecture, networks, databases, security and the social impact of computing. A computer follows instructions; it does not understand goals in the human sense.

**Algorithm:** a finite, precise sequence of steps for solving a class of problems. A good algorithm has clearly defined input and output, unambiguous steps, and terminates. **Program:** an algorithm expressed in a programming language so a computer can execute it. **Hardware** is the physical equipment; **software** is the programs and related instructions/data that make hardware useful.

### Brief history and memorisable milestones
- **Abacus (ancient):** a manual aid for arithmetic; not a programmable electronic computer.
- **Pascaline (1642):** Blaise Pascal's mechanical adding/subtracting machine.
- **Leibniz stepped reckoner (late 1600s):** mechanical arithmetic including multiplication/division.
- **Jacquard loom (1801):** punched cards controlled weaving patterns, demonstrating stored/encoded instructions.
- **Charles Babbage (19th century):** Difference Engine for calculation; Analytical Engine proposed a general-purpose design with a store (memory), mill (processor), input and output. Ada Lovelace wrote an algorithm intended for the Analytical Engine and is often described as an early programmer.
- **Herman Hollerith (1890 US census):** punched-card tabulating equipment helped automate data processing.
- **Colossus (1940s):** electronic, programmable wartime code-breaking machine; special-purpose.
- **ENIAC (completed 1945, announced 1946):** early large-scale general-purpose electronic digital computer; initially programmed through switches/cables.
- **Stored-program concept / von Neumann architecture (mid-1940s):** instructions and data held in memory, enabling flexible program changes.
- **Transistor (late 1940s onward):** replaced bulky, hot vacuum tubes; integrated circuits and then microprocessors enabled smaller, cheaper systems.

**Exam distinction:** distinguish a mechanical calculator from an electronic computer, a special-purpose machine from a general-purpose one, and hardware advances from the stored-program/programmability idea.

### Computer generations
Generation boundaries vary slightly between texts; learn the defining technology and broad consequence, not just dates.

| Generation | Main technology | Typical consequences / examples |
|---|---|---|
| First (c. 1940s–1950s) | Vacuum tubes; punched cards/paper tape | Very large, hot, power-hungry; machine language; e.g. ENIAC |
| Second (c. 1950s–mid-1960s) | Transistors | Smaller, faster, more reliable and energy-efficient; assembly and early high-level languages |
| Third (c. mid-1960s–1970s) | Integrated circuits (ICs) | Many components on chips; improved cost, reliability and operating systems/multiprogramming |
| Fourth (c. 1970s onward) | Microprocessors using VLSI; personal computers | CPU on a chip, inexpensive PCs, networks, mobile and embedded systems |
| Fifth (often used as a broad current/future label) | AI-oriented, parallel and knowledge-based computing | Natural-language interfaces, machine learning and advanced parallel processing; not a universally agreed strict boundary |

**VLSI** means very-large-scale integration: a very large number of circuit components integrated on one chip. Do not confuse generations with computer size categories (microcomputer, mainframe, supercomputer), which classify systems by capacity/use.

### Hardware, software and the stored-program computer
**Hardware examples:** CPU, main memory (RAM/ROM), storage drive/SSD, keyboard, display, network interface. **Software examples:** operating systems, device drivers, compilers, utilities and application programs. **Firmware** is software stored in non-volatile memory that controls a device.

- **System software** manages the computer and provides a platform (e.g. operating system, drivers, utilities, language translators).
- **Application software** performs user tasks (e.g. word processing, browsers, accounting).
- **Input devices** send data/commands in; **output devices** present results; some devices do both.
- **CPU** executes instructions. Its **control unit (CU)** directs operations; **arithmetic-logic unit (ALU)** performs arithmetic and logical comparisons; **registers** are very fast, small CPU storage.
- The **fetch–decode–execute cycle:** fetch the next instruction from memory, decode what it means, execute it, then update state/program counter and repeat. Clock rate is cycles per second (Hz), but performance also depends on architecture, cores, memory, workload and other factors.
- **Main memory:** RAM is read/write, volatile working memory; ROM is non-volatile and commonly holds startup/firmware instructions (modern implementations can be rewritable). **Secondary storage** (SSD, HDD, optical/flash media) retains data without power and normally has greater capacity but slower access than registers/cache/RAM.

### Data and information
**Data** are recorded symbols, measurements or observations; **information** is data processed, organised or interpreted so it is meaningful for a purpose. Example: individual daily temperature readings are data; their average and trend for a town are information. Context and quality matter: inaccurate input can produce misleading output (**“garbage in, garbage out”**).

Computers encode all kinds of data as bits. A **bit** is a binary digit, 0 or 1; a **byte** is conventionally 8 bits. Text is encoded with character sets (Unicode supports characters across many scripts); images use pixels and colour values; sound is represented by samples; instructions and numbers also have binary representations. The same bit pattern has meaning only under an agreed encoding/format.

### Basic computer architecture
A simple stored-program model has:
1. **Input**: capture data/instructions.
2. **Memory/storage**: hold working data and programs (primary memory) or keep them long-term (secondary storage).
3. **CPU**: CU coordinates; ALU operates on data; registers hold immediate values/instructions.
4. **Output**: deliver processed results.
5. **Communication pathways/buses**: move data, addresses and control signals between components.

The **von Neumann model** stores program instructions and data in the same read/write memory and uses the CPU fetch–decode–execute cycle. A common limitation is the **von Neumann bottleneck**: CPU and memory communicate over a shared path, so transfer bandwidth can limit performance. **Cache** is small, fast memory that keeps frequently/recently used data close to the CPU. A **Harvard architecture** uses separate instruction and data memories/paths; many real processors use hybrid designs.

### Number systems and worked conversions
A positional number system has a **base/radix**; each digit's place value is a power of that base. Valid digits range from 0 to base−1. Binary (base 2) uses 0–1; octal (base 8) uses 0–7; decimal (base 10) uses 0–9; hexadecimal (base 16) uses 0–9 and A–F, where A=10, B=11, …, F=15.

**Place-value formula:** for digits `d_n … d_1 d_0 . d_-1 d_-2 …` in base `b`, value = `Σ(d_i × b^i)`. For integer decimal-to-base conversion, repeatedly divide by the target base and read remainders from bottom to top. For fractions, repeatedly multiply the fractional part by the target base and read each integer part in order.

**Worked 1 — binary to decimal:**
`(101101.01)₂ = 1×2⁵ + 0×2⁴ + 1×2³ + 1×2² + 0×2¹ + 1×2⁰ + 0×2⁻¹ + 1×2⁻²`
`= 32 + 8 + 4 + 1 + 0.25 = (45.25)₁₀`.

**Worked 2 — decimal to binary by repeated division:**
`156 ÷ 2 = 78 r0; 78 ÷ 2 = 39 r0; 39 ÷ 2 = 19 r1; 19 ÷ 2 = 9 r1; 9 ÷ 2 = 4 r1; 4 ÷ 2 = 2 r0; 2 ÷ 2 = 1 r0; 1 ÷ 2 = 0 r1`.
Read remainders upward: `(156)₁₀ = (10011100)₂` (check: 128+16+8+4=156).

**Worked 3 — binary to octal by grouping:**
Group bits in threes from the binary point, padding with zeros if needed:
`(101101.01)₂ = 101 101 . 010₂ = (55.2)₈` because `101₂=5`, `101₂=5`, and `.010₂` is the octal fractional digit 2. Check: `55.2₈ = 5×8 + 5 + 2×8⁻¹ = 45.25₁₀`.

**Worked 4 — binary to hexadecimal by grouping:**
Group bits in fours from the point:
`(101101.01)₂ = 0010 1101 . 0100₂ = (2D.4)₁₆` (`1101₂=D`, `0010₂=2`). Check: `2D.4₁₆ = 2×16 + 13 + 4×16⁻¹ = 45.25₁₀`.

**Worked 5 — octal/hexadecimal to decimal:**
`(753)₈ = 7×8² + 5×8¹ + 3×8⁰ = 448+40+3 = (491)₁₀`.
`(A3.F)₁₆ = 10×16 + 3 + 15×16⁻¹ = 163 + 0.9375 = (163.9375)₁₀`.

**Useful facts/formulas:** one hex digit = 4 binary bits; one octal digit = 3 binary bits. Binary integer range for `n` unsigned bits is `0` to `2ⁿ−1`; there are `2ⁿ` distinct patterns. For signed two's-complement `n`-bit integers, range is `−2⁽ⁿ⁻¹⁾` to `2⁽ⁿ⁻¹⁾−1`. Do not mix signed and unsigned interpretation. Prefix/base notation such as `(101)₂` prevents ambiguity.

### Storage units
- `1 bit (b)` = one binary digit; `1 byte (B)` = 8 bits. Capitalisation matters: b is bit, B is byte.
- Decimal SI units: `1 kB = 10³ B`; `1 MB = 10⁶ B`; `1 GB = 10⁹ B`; `1 TB = 10¹² B`.
- Binary IEC units: `1 KiB = 2¹⁰ B = 1,024 B`; `1 MiB = 2²⁰ B`; `1 GiB = 2³⁰ B`; `1 TiB = 2⁴⁰ B`.
- Some courses/texts informally use KB/MB for powers of 1,024; state which convention you use and follow the question's convention. Network speeds are often bits/s, while file sizes are usually bytes: `8 bits = 1 byte` (ignoring protocol overhead).
- For uncompressed storage estimates: `size in bits = number of stored items × bits per item`; `size in bytes = bits ÷ 8`, allowing for metadata, headers, padding and compression where relevant.

### Likely exam topics and quick checks
Be ready to define computer science, algorithm, data/information, hardware/software, system/application software, bit/byte and volatile/non-volatile; compare generations and explain the technology-to-impact link; label CPU/CU/ALU/registers/memory/input/output and describe fetch–decode–execute; explain the stored-program concept and von Neumann bottleneck; convert between binary, decimal, octal and hexadecimal (show place values, remainders or grouping); calculate a bit/byte capacity and distinguish decimal from binary units. Show working, include the base in answers, pad grouped binary correctly, and sanity-check conversions by converting back.

### Practice: 10 short questions with answers
1. **Q:** What does computer science study? **A:** Computation and the representation, processing, storage and communication of information, including methods for solving problems.
2. **Q:** Give one difference between data and information. **A:** Data are recorded raw facts/symbols; information is data organised or interpreted to be meaningful in context.
3. **Q:** What is the main technology associated with the first computer generation? **A:** Vacuum tubes.
4. **Q:** Name the two main CPU units and one role of each. **A:** CU directs/coordinates instruction execution; ALU performs arithmetic and logical operations.
5. **Q:** What is the fetch–decode–execute cycle? **A:** The CPU retrieves an instruction, interprets it, carries it out and proceeds to the next instruction.
6. **Q:** Convert `(11010)₂` to decimal. **A:** `16+8+2 = (26)₁₀`.
7. **Q:** Convert `(45)₁₀` to binary. **A:** `(101101)₂` (`32+8+4+1`).
8. **Q:** Convert `(11110110)₂` to hexadecimal. **A:** Group as `1111 0110`; `(F6)₁₆`.
9. **Q:** How many bits are in 3 bytes, and how many bytes are in 1 KiB? **A:** 24 bits; 1,024 bytes.
10. **Q:** State one difference between RAM and secondary storage. **A:** RAM is typically volatile working memory; secondary storage is non-volatile long-term storage.
