# Data dictionary

`frame` is a zero-based tick; `seconds` is frame/10. `object` is scoring truth. `true_x`, `true_y` are pixel centers. `noise_x`, `noise_y` are standard-normal draws; `drop_draw` is uniform on [0,1). `occluded` masks hidden vehicles. `x`,`y` are observed pixels, missing on dropout. `track` is an inferred ID. `estimate_x`,`estimate_y` are matched estimated pixels. `error` is Euclidean error in px; `switch` flags ID changes.
