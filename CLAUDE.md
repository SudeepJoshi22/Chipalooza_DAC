# Project context: 12-bit DAC for Chipalooza Challenge #4 (Sky130)

## STATUS 2026-12-29 (read this first; older sections below are history)
- **Main design since 2026-12-29 (user's decision): `designs/hybrid_v2` (`hybrid12.sch`).** Same principle as v1 (`designs/hybrid`, kept for comparison): 6+2+4,
  current cells + R-2R. New: class-AB amplifier (settles in 0.8 us instead of 3.7), larger servo input pair, snake order, self-timed latches (no glitch).
- Read `designs/hybrid_v2/README.md`, `log/LESSONS.md` (what was tried) and `log/NEXT.md` (unfinished simulations, ideas) in that folder.
- Experiments go on branch `explore-hybrid-v2`, where the user allows free exploration (2026-12-29). Adopting a result into `main` is the user's decision.
- Bench: a design with latches needs `latch_twin: true` and `dc_netlist:` in its YAML (`bench/dacbench/twin.py`). Digital timing: `tools/digbench.py`.
- One full-DAC simulator needs up to 1.8 GB; at most 3 at once on this laptop.

## STATUS 2026-12-27
- **Architecture chosen by the user on 2026-12-27: C, current-steering, `designs/hybrid` (`hybrid12.sch`). It was the main design until 2026-12-29 (now v1).** 6 unary + 2 binary
  bits, 4 LSBs through an R-2R ladder, unit current 0.5 uA, half-scale core, two-stage x2 output amplifier, unit resistor
  2.85/111. Why: `docs/design_selection.md`. How it works: `designs/hybrid/README.md`. Brief: `designs/hybrid/DESIGN.md`. Results: `designs/hybrid/RESULTS.md`.
- Dates on the challenge site (read 2026-12-27; they replace the older ones below): schematic review week of **4 Jan 2027**, layout
  review week of 8 Feb, final review week of 8 Mar, tapeout 19 May. 44 proposals accepted for up to 18 projects. Harness being
  ported: github.com/RTimothyEdwards/sky130_ocd_chipalooza (slot pinout is there, slot size is not).
- `designs/hybrid66` (6-bit string + 6-bit R-2R) was not chosen. Keep it in the repo as the comparison design; do not delete it.
- `designs/hybrid/DESIGN.md` section 7 lists the decisions that are still open. Ask the user; do not choose.
- Bench: static decks now carry one dummy event-driven instance (WARM_START in `bench/dacbench/deck.py`), which makes DC
  sweeps of large netlists about 30 times faster. Both self-tests pass with it.

## STATUS 2026-12-15
- Behavioural A/B/C models in `explore/` (user's patch); error budget in `explore/budget_results.md`. Deciding
  inputs still missing: buffer offset MC, resistor matching vs size (A/B), current-cell headroom/r_out (C); C needs a
  decision on full scale vs headroom.
- `designs/series_r`: 12-bit straight scale-up of the imported 8-bit block (user's decisions); needs ~15 GB per
  ngspice run, not simulated. `designs/rdac3v_8bit`: exact import; its follower_amp input diode leaks ~2.9 uA.
- Containers are memory-capped (IIC_MEM). WSL once crashed from an uncapped 20k-transistor run: measure first.

## STATUS 2026-12-02
- The proposal (v3) was ACCEPTED. `proposal/rdac12_proposal.tex` is now v3 and is THE spec (reference only, not
  compiled). v2 is in git history. Power/area and the schedule table are commented out in v3 (not committed limits).
- Phase: schematic design. (Gate date and architecture: see the 2026-12-27 status above.)
- ROLE RULE (user, 2026-12-02): Claude does infra, tooling and verification only. Every analog design decision
  (architecture, split, sizes, buffer choice, spec interpretation, trims) is ASKED, never made.
- Infra: `bench/` = test bench for any DAC schematic (see bench/README.md). Designs live in `designs/<name>/*.yaml`.
  `bench/spec_v3.yaml` = the v3 limits + measurement conditions; lines marked INTERPRETATION await the user's review.
  Verified by `bench/tests/test_metrics.py` (math) and `bench/tests/test_golden.py` (end to end, behavioural DACs).
- Toolchain: Docker image pinned by digest in `scripts/env.sh` (release 2026.09); `scripts/setup.sh` = handover start
  point (checks Docker, pulls image, runs bench self-tests). dk.sh/gui.sh run as the calling user, return the command's
  exit status.
- `r2r12/` = flow-learning vehicle (rejected architecture); its old tb.py/analyze.py are superseded by bench/.
- Simulator lessons: default reltol=1e-3 hides ~1 LSB at 12 bit (bench tightens it); PDK spinit's `option klu`
  makes DC sweeps fail Newton (bench drops it); .noise does not work with KLU; never use `uic` for settling tests.

Handoff notes from an earlier Claude session (Nov 2026). Read this first, then
`rdac12_proposal.tex` and `model/hybrid_mc.py`.

## Who and what
- The user is new to analog design and is preparing a proposal for the
  Chipalooza Challenge #4 (Open Circuit Design, Sky130 via Chip Foundry).
- Goal: propose an analog/mixed-signal IP block that gets onto the tapeout.
- Chosen block: a 12-bit voltage-output DAC. Architecture still being finalised.
- The user writes documents in LaTeX.

## Challenge #4 facts (from opencircuitdesign.com/chipalooza, read 2026-11-11/15)
- Proposals due **Monday 23 Nov 2026**, emailed to chipalooza@opencircuitdesign.com.
- Interest survey: https://forms.gle/bsKn8W44M9gQoc2R6
- Forum (announcements, questions): https://fossi-chat.org/#chipalooza
- Rules: https://opencircuitdesign.com/chipalooza/rules-4.html
- Proposal must contain: block type; I/O list incl. test ports (note pins needing
  low resistance to the pad); functional description; target spec (min/typ/max,
  absolute limits); test-plan outline. CV and equipment list go as **separate
  attachments**; no personal or institutional details in the proposal itself.
- Review gates: proposal (week of 23 Nov 2026), schematic + pre-layout sim
  (week of 28 Dec), layout + post-layout sim (week of 1 Feb 2027, slots
  assigned), final in-slot review (week of 22 Feb), tapeout 19 May 2027.
- Award $1500 per project (half at tapeout, half on published measurements).
- Up to 18 projects per chip; more proposals may be accepted than fit; designs
  are ranked only if more than 18 finish. Challenge #2 had 38 proposals → 18 taped out.
- Must be verifiable with open-source tools (xschem, ngspice, Magic, KLayout,
  Netgen, CACE); public repo; Apache 2.0 preferred; post-layout PVT up to ≥110 °C.
- Design must exist as a standalone layout plus a version in the slot wrapper.
- Per-slot resources (Sky130): 1.8 V digital and 3.3 V analog supplies;
  one bandgap-referenced bias voltage; up to 2 bias currents; up to 24 digital
  control inputs and 12 status outputs (via SPI); up to 4 shared analog lines
  (multiplexed, not for high-frequency); up to 3 dedicated pads of any pad type.
  Slot size and harness repo for Sky130 not yet published.
- Gaps the rules name: PLLs, programmable filters, data converters.
- The 2024 Efabless spec sheet (not linked from the current site) lists
  "12-bit resistive DAC" as wanted (priority 2), never delivered:
  https://docs.google.com/spreadsheets/d/132YkMiYaM0iHML5feT1yWLQIvP-pCM0lCArM9f1LxhM

## Architecture decisions so far
1. Full 4,096-resistor string (first proposal draft, in the .tex): **rejected**.
   Area scaled from the 8-bit DAC's layout (~50 µm² per tap) is ~0.2 mm² for the
   array alone; the IHP slot estimate was ~0.13 mm².
2. Plain 12-bit R-2R: **rejected**. Needs ~0.01–0.02 % resistor matching;
   Sky130 has only poly resistors (one designer's sim: ~1.4 % σ for a 1×20 µm
   xhrpoly pair). Literature: every 12-bit CMOS R-2R found uses segmentation,
   calibration or thin film.
3. **Current choice (user likes it): 6+6 hybrid.**
   - Upper 6 bits: 64-resistor coarse string → taps V_k, V_k+1.
   - Two buffers A and B with **leapfrog** switching: A only on even taps,
     B only on odd taps, so each coarse tap is always produced by the same
     buffer → monotonic at segment boundaries for offset difference < 51.6 mV.
   - Lower 6 bits: voltage-mode 6-bit R-2R ladder between the two buffer
     outputs; its legs switch between the buffers, and the roles (and the
     termination leg) swap on odd segments.
   - Output buffer to the pad.
   - The .tex file still describes the full string; it needs rewriting to the
     hybrid once the user confirms.

## Monte Carlo results (model/hybrid_mc.py, 400 chips per row, 12-bit LSB = 0.806 mV)
- Leapfrog: 100 % monotonic up to 5 mV buffer offset; fixed buffers fail
  (89 % monotonic at 0.5 mV, 68 % at 1 mV).
- Buffer offset sets INL: σ 0.5 mV → 99.8 % meet ±4 LSB; 1 mV → 90 %;
  2 mV → 59 %; 5 mV → 28 %. **Biggest risk.**
- Resistor mismatch (coarse and fine): 0.1 % → 98 %, 0.3 % → 91 %,
  1 % → 30 %, 1.4 % → 6.5 % meeting ±4 LSB. Coarse units need 0.1–0.3 %.
- R-2R alone tolerates ~1 % mismatch (99.8 % monotonic), 2 % → 96 %.
- Switch Ron ≤ 5 % of unit R is fine; 10 % → DNL −1.9, 59 % monotonic.
- 1 % gradient on a straight coarse layout → 0.2 % yield; interleave rows.
- Not modelled: buffer rail swing, gain error, settling, Ron voltage
  dependence, leakage at 110 °C, resistor voltage coefficient.

Other scripts in model/: dacmc.py (string vs R-2R), grad.py (gradients and
row interleaving), seg.py (segmented string with/without leapfrog).

## Reusable open IP
- sky130_ef_ip__rdac3v_8bit (fossi-foundation): resistor string with a binary
  switch tree (256 R, 510 transmission gates, 8 in series), `passtrans` TG cell
  (5 V devices, NMOS W0.65/PMOS W1, L0.5), `level_shifter` (sky130_fd_sc_hvl
  lsbuflv2hv_1 + inverter chain), CACE scripts inl.py/dnl.py/offset/gain.
  Notes: code 0 = Vlow + 1 LSB; `ena` only powers the buffer; enable polarity
  in docs (active low) disagrees with the schematic (active high).
  Its CACE sim fails INL (~4 LSB) and offset/gain, DNL passes → buffer near rails.
- sky130_rodovalho_ip__lpopamp: rail-to-rail I/O class-AB op-amp, 10 µA bias,
  enable pins in 3.3 V domain; no offset spec → simulate offset first.
- follower_amp (from sky130_ef_ip__samplehold): buffer used in the 8-bit DAC.
- isolated_switch (chipalooza_projects_1), sky130_ef_ip__biasgen, hvl std cells.
- Template (IHP, adaptable): https://github.com/simi1505/sg13cmos5l_chipalooza_analog_project/
- Silicon: test chip 2 parts arrived summer 2026; no published RDAC results.
  The 8-bit **current** DAC capture in chipalooza_projects_2
  (firmware/chipalooza_test_idac/) shows backward steps (non-monotonic).

## Update 2026-11-18: spec first, architecture open
- Decision (user): freeze the SPEC first, choose the architecture afterwards. Candidates: A = 64R coarse string +
  leapfrog buffers + 64R fine string; B = coarse string + R-2R interpolator (split 6+6 / 5+7 / 7+5 not fixed);
  C = current-steering (not simulated yet). Items 3 above ("current choice") is therefore no longer a commitment.
- `proposal/rdac12_proposal.tex` was rewritten (v2) around the spec table, with the 8-bit block as baseline
  (limits and worst simulated values taken from its CACE yaml/summary) and an evidence appendix. NOT compiled
  (no LaTeX on host or in the container): build it with `pdflatex` twice or on Overleaf.
- Spec values proposed (12 bit, 3.3 V, 100 kohm || 30 pF load): DNL +-1 LSB, INL +-4 LSB buffered (codes 128..3967) /
  +-3 LSB core, offset +-10 mV, gain +-1 %FS, linear range 0.1..avdd-0.1 V, settling 5/20 us typ/max, noise 20/50 uV rms,
  Idd 250/500 uA enabled (worse than the 8-bit block; explained in the text), 1 uA disabled, area <= 0.12 mm^2.
  Fallback if buffered INL fails at the schematic gate: re-specify at +-8 LSB, keep DNL, core INL carries the 12-bit claim.
- Evidence gaps: lpopamp offset Monte Carlo unfinished; no current-steering evaluation; all numbers are PDK-model
  simulations, none silicon. See docs/findings.md and docs/r2r12_results.md.
- Candidate C (current steering) reading notes and first-pass analysis: `docs/design_exploration.md`. The ICAPC 2023 paper
  (DOI 10.1109/ICAPC61546.2023.00090, Li et al.) could not be fetched; the user pasted its first part (abstract to Fig. 2
  caption): 12-bit, 200 MS/s, 5+3+4 segmentation, random-walk layout, node number lost in the paste, NO results included.
  ADI tutorial (Mercer, wiki.analog.com cmos-dac-chapter) was read. Main C risks: output range vs headroom, gain vs bias/R spread.
- 8-bit baseline facts: limits INL/DNL +-2 LSB, offset -2..+1 %FS, gain +-2 %FS, Idd typ 170 / max 250 uA;
  simulated worst INL 4.0 LSB (1.56 %FS), offset 10.2 %FS, gain 4.2 %FS; load 100 Mohm / 100 fF; area 0.0132 mm^2.

## Simulator gotcha (2026-11-19)
- ngspice reads `.spiceinit` from the INPUT FILE's folder; the container's ~/.spiceinit is ignored. `tb.py` writes
  `sim/.spiceinit` (enable_noisy_r etc.). Before this fix every .noise result had noiseless poly resistors.

## Open questions (draft forum post exists; ask before finalising specs)
1. Sky130 resistor mismatch coefficient for res_high_po / res_xhigh_po /
   res_generic_po; is per-instance resistor Monte Carlo fixed (open_pdks #445)?
2. Measured resistance gradients; recommended layout practice.
3. Measured offset of lpopamp / follower_amp on test chips 1 and 2.
4. Measured INL/DNL of rdac3v_8bit; cause of the IDAC backward steps.
5. g5v0d10v5 TG leakage models at 110 °C.
6. Sky130 slot size, bias values, shared-line resistance; is a 12-bit DAC
   already proposed?

## Next steps
1. Fill in the survey; post the forum questions.
2. Set up IIC-OSIC-TOOLS (Docker) in WSL; run CACE on rdac3v_8bit to learn the flow.
3. Monte Carlo the offset of lpopamp and follower_amp (200 runs) → pick the
   inner buffers or add a trim; relax INL target if offset σ > ~1 mV.
4. Rewrite rdac12_proposal.tex for the hybrid (diagram, I/O incl. test paths
   for buffer A/B outputs, spec with provisional INL, test plan), then submit.

## Working conventions with this user
- Explain concepts plainly with worked numbers; the user is learning.
- Cite sources; say clearly when something is from memory or unverified.
- Keep personal details out of the proposal document.
