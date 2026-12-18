# Aurora Physics Engine

![planets.png](planets.png)

Aurora physics engine is an open-source engine designed so that any physicist or researcher can plug in values and see how specific settings simulate. For example, a satellite data analyser can plug in the velocities, mass and position and the simulation using ```pygame``` will simulate the satellites path around the globe.

## Features

- Gravity Engine
- Collision Engine (Work In Progress)
- Liquid Simulation (Work In Progress)

## Libraries Used

I used ```pygame``` to render the object inside the engine, including creating objects and time steps for calculating positions. I also used ```questionary``` to make selecting from multiple options easier. Aside from those libraries I also used ```math``` for calculating values and ```random``` to randomly spawn objects the screen during the random option.

## Installation

Currently, the latest version of PlanetSim is available as a release. You might have to run either ```chmod +x [PATH_TO_FILE]``` or ```xattr -d com.apple.quarantine [PATH_TO_FILE]```.
