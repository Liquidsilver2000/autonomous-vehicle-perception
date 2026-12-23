# Methodology

Three fictional vehicles traverse a 320-pixel-wide scene for 180 frames at 10 Hz. Paths intersect. Gaussian measurement jitter and a shared uniform dropout draw perturb each detection. Vehicle 2 also disappears near the crossing.

Compute time in seconds; mask occluded measurements and sort surviving detections by horizontal position. Only coordinate arrays enter the trackers.

Predict position with a constant-velocity Kalman filter, then apply one-to-one minimum-distance assignment within 18 pixels. Unmatched detections start tracks. Tracks expire after four consecutive missed frames. The last-observation baseline uses the same assignment, detections and expiry.

Within each frame, match estimated positions to truth one-to-one within 14 px. Match rate uses all object-frames. Error averages the Euclidean distance of matched pairs. A switch is a change in assigned track since the previous match for that object, including after gaps.

A low mean error can conceal lost identities because unmatched objects contribute only to match rate. Inspect all three metrics together.

Scoring is a gated nearest-position comparison in a flat synthetic image plane. Ambiguous crossings can switch assignments. There is no real camera or vehicle control.
