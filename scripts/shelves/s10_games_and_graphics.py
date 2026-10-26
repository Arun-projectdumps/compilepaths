"""Shelf 10: Games & Graphics.

Boundaries:
- Game Development = programming games in an engine, from 2D to multiplayer and shipping.
- Game Design = designing play: mechanics, systems, levels, narrative and playtesting.
- Graphics Programming = rendering: graphics APIs, shaders, lighting and GPU rendering techniques.
- Technical Art = the bridge between artists and engineers: assets, shaders, rigs, VFX and pipelines.

The engine choice block is shared by all four, so whichever engine a learner picks counts everywhere.
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s08_systems_and_low_level import CPP

# ---------- shared blocks ----------
GAME_ENGINE = B("game-engine", "Game Engine", "Choice", "One engine to build in; the concepts transfer between them.",
    t("unity", "Unity", "Recommended"),
    t("unreal-engine", "Unreal Engine", "Recommended"),
    t("godot", "Godot", "Alternative"))
GAME_MATH = B("game-math", "Math for Games & Graphics", "Core", "The maths that moves and draws everything on screen.",
    c("linear-algebra", "Linear algebra"),
    c("vectors-trigonometry", "Vectors & trigonometry"),
    c("transformations-3d", "3D transformations & coordinate spaces"),
    c("quaternions", "Quaternions & rotations"))
SHADERS = B("shader-programming", "Shader Programming", "Core", "Programs that run on the GPU to draw every pixel.",
    c("shaders-intro", "Vertex & fragment shaders"),
    t("hlsl-glsl", "HLSL / GLSL"),
    c("shader-graphs", "Shader graphs & node materials"),
    c("lighting-models", "Lighting models (Phong, PBR)"))
GAME_PERF = B("game-performance", "Game Performance", "Core", "Hit a steady frame rate on your target hardware.",
    c("frame-budget-profiling", "Profiling & the frame budget"),
    c("draw-calls-batching", "Draw calls & batching"),
    c("culling-lod", "Culling & level of detail"),
    c("memory-pooling", "Memory & object pooling"))
GIT_LFS = B("version-control-games", "Version Control for Games", "Core", "Version code and large binary assets.",
    L("version-control", "Version Control"),
    c("git-lfs", "Git LFS for large assets"),
    t("perforce", "Perforce", "Optional"))
PROCEDURAL = c("procedural-generation", "Procedural generation")

BRANCHES = []

# ---------- 1. Game Development ----------
BRANCHES.append(dict(slug="game-development", name="Game Development", prefix="gamedev",
  notes=[
    "Game fundamentals (the game loop, math, input) come before an engine, so engine features make sense.",
    "One engine is chosen early and its language follows: C# for Unity, C++ or Blueprints for Unreal, GDScript for Godot.",
    "2D comes before 3D, because the same ideas are much easier to debug in two dimensions.",
    "Game architecture and AI come after the first games are built, when there is code to organise.",
    "Shipping is a full stage: finishing and releasing a game is the skill studios hire for."],
  stages=[
    ("Foundations", [
        B("game-dev-basics", "How Games Work", "Core", "The core ideas every game is built on.",
          c("game-loop", "The game loop"),
          c("input-handling", "Input handling"),
          c("collisions-physics", "Collisions & physics basics"),
          c("game-states", "Game states & scenes")),
        GAME_MATH]),
    ("Engine & Language", [
        GAME_ENGINE,
        B("engine-language", "Engine Language", "Choice", "The language for the engine you chose.",
          t("csharp", "C#"),
          L("modern-cpp", "Modern C++"),
          t("blueprints", "Unreal Blueprints"),
          t("gdscript", "GDScript")),
        GIT_LFS]),
    ("Making Games", [
        B("2d-games", "2D Games", "Core", "Build complete 2D games.",
          c("sprites-animation", "Sprites & animation"),
          c("tilemaps", "Tilemaps"),
          c("2d-physics", "2D physics")),
        CP("gamedev-beginner-projects", "Beginner Project Ideas",
           "Finish three small 2D games (e.g. Pong, a platformer, a top-down shooter), each with a title screen and a game-over state.")]),
    ("3D & Systems", [
        B("3d-games", "3D Games", "Core", "Move into three dimensions.",
          c("3d-scenes-cameras", "3D scenes, cameras & lighting"),
          c("importing-3d-assets", "Importing 3D assets"),
          c("character-controllers", "Character controllers")),
        B("game-architecture", "Game Architecture", "Core", "Keep a growing game's code manageable.",
          c("ecs", "Entity-component-system"),
          c("game-patterns", "Game programming patterns"),
          c("state-machines-games", "State machines"),
          c("save-systems", "Save systems")),
        B("game-ai", "Game AI", "Core", "Make enemies and characters behave believably.",
          c("pathfinding-astar", "Pathfinding (A*)"),
          c("behavior-trees", "Behaviour trees"),
          c("steering-behaviors", "Steering behaviours")),
        B("game-audio-ui", "Audio & UI", "Core", "Sound and interface that make a game feel finished.",
          c("game-audio", "Game audio"),
          c("game-ui-hud", "Game UI & HUD")),
        CP("gamedev-intermediate-projects", "Intermediate Project Ideas",
           "Build a 3D game with enemy AI, a save system and a menu, and enter it in a game jam.")]),
    ("Multiplayer, Performance & Shipping", [
        B("multiplayer", "Multiplayer", "Optional", "Games played together over a network.",
          c("netcode-sync", "Netcode & state synchronisation"),
          c("client-server-p2p", "Client-server vs peer-to-peer"),
          c("lag-compensation", "Lag compensation & prediction")),
        GAME_PERF,
        B("shipping-games", "Shipping Games", "Core", "Release, sell and support a game.",
          t("steamworks", "Steam & Steamworks"),
          t("itch-io", "itch.io"),
          c("platform-porting", "Console & mobile porting"),
          c("game-monetization", "Monetisation models")),
        B("ai-in-game-dev", "AI in Game Development", "Optional", "Use AI tools for code and assets responsibly.",
          c("ai-assisted-game-dev", "AI tools for code & prototyping"),
          c("ai-generated-assets", "AI-generated assets & their licensing")),
        CP("gamedev-advanced-projects", "Advanced Project Ideas",
           "Release a polished game on itch.io or Steam, with a trailer, store page, bug fixes after launch and a post-mortem.")]),
  ]))

# ---------- 2. Game Design ----------
BRANCHES.append(dict(slug="game-design", name="Game Design", prefix="gamedesign",
  notes=[
    "Design theory (MDA, core loops, motivation) comes first, so designs are judged by the experience they create.",
    "Paper prototyping comes before the engine: ideas are cheaper to test on paper.",
    "Systems, level and narrative design each get a block, as they are separate specialisations in studios.",
    "Playtesting is core; a design is only as good as what players actually do with it.",
    "The engine block is shared with Game Development, so designers who prototype in an engine keep that progress."],
  stages=[
    ("Design Foundations", [
        B("game-design-foundations", "Game Design Foundations", "Core", "What makes play engaging.",
          c("mda-framework", "MDA framework"),
          c("core-loops", "Core loops"),
          c("player-motivation", "Player motivation & psychology"),
          c("genres-conventions", "Genres & conventions")),
        B("prototyping-design", "Prototyping", "Core", "Test ideas quickly and cheaply.",
          c("paper-prototyping", "Paper prototyping"),
          c("digital-prototyping", "Digital prototyping")),
        CP("gamedesign-beginner-projects", "Beginner Project Ideas",
           "Design a board or card game, playtest it with five people and rewrite the rules twice based on what you see.")]),
    ("Design Disciplines", [
        B("systems-design", "Systems & Economy Design", "Core", "Design the rules and numbers behind the game.",
          c("game-economy-balancing", "Game economy & balancing"),
          c("progression-rewards", "Progression & rewards"),
          c("balancing-spreadsheets", "Balancing with spreadsheets")),
        B("level-design", "Level Design", "Core", "Build spaces that guide and challenge players.",
          c("level-design-principles", "Level design principles"),
          c("greyboxing", "Greyboxing & blockouts"),
          c("pacing-flow", "Pacing & flow")),
        B("narrative-design", "Narrative Design", "Core", "Tell stories through play.",
          c("game-narrative", "Game narrative & storytelling"),
          t("twine-ink", "Twine / ink"))]),
    ("Building & Testing", [
        GAME_ENGINE,
        B("playtesting-analytics", "Playtesting & Analytics", "Core", "Learn what players actually do.",
          c("playtesting", "Running playtests"),
          c("usability-testing", "Usability testing"),
          c("game-analytics", "Game analytics & telemetry")),
        CP("gamedesign-intermediate-projects", "Intermediate Project Ideas",
           "Prototype a level or system in an engine, run two rounds of playtests and document what changed and why.")]),
    ("Professional Practice", [
        B("design-documentation-games", "Communicating Designs", "Core", "Get a team to build what you designed.",
          c("game-design-documents", "Game design documents"),
          c("pitching-games", "Pitching a game")),
        B("design-ethics-business", "Monetisation & Ethics", "Core", "Design that respects players.",
          c("game-monetization", "Monetisation models"),
          c("ethical-game-design", "Ethical design (dark patterns, loot boxes)"),
          c("accessibility-games", "Accessibility in games")),
        CP("gamedesign-advanced-projects", "Advanced Project Ideas",
           "Lead the design of a game jam team: a one-page design, a playable build and a playtest report.")]),
  ]))

# ---------- 3. Graphics Programming ----------
BRANCHES.append(dict(slug="graphics-programming", name="Graphics Programming", prefix="graphics",
  notes=[
    "C++ and linear algebra come first; every graphics API is C or C++, and every image is matrix maths.",
    "The rendering pipeline is learned conceptually before an API, so API calls map onto stages you understand.",
    "OpenGL is recommended for learning; Vulkan, DirectX 12 and Metal are taught as the modern, explicit alternatives.",
    "Lighting and materials come before advanced rendering, because physically based shading is the base of modern renderers.",
    "GPU architecture is linked from the GPU Programming branch."],
  stages=[
    ("Foundations", [CPP, GAME_MATH]),
    ("The Pipeline", [
        B("rendering-pipeline", "The Rendering Pipeline", "Core", "How triangles become pixels.",
          c("rasterization", "Rasterization"),
          c("gpu-graphics-pipeline", "The GPU graphics pipeline"),
          c("depth-blending", "Depth buffers & blending"),
          c("textures-sampling", "Textures & sampling")),
        B("graphics-api", "Graphics API", "Choice", "One API to program the GPU with.",
          t("opengl", "OpenGL", "Recommended"),
          t("vulkan", "Vulkan", "Alternative"),
          t("directx12", "DirectX 12", "Alternative"),
          t("metal", "Metal", "Alternative"),
          t("webgpu", "WebGPU", "Alternative")),
        CP("graphics-beginner-projects", "Beginner Project Ideas",
           "Render a textured, lit 3D model with a moving camera from scratch in OpenGL or WebGPU.")]),
    ("Shading & Rendering", [
        SHADERS,
        B("advanced-rendering", "Advanced Rendering", "Core", "Techniques used in modern engines.",
          c("shadow-mapping", "Shadow mapping"),
          c("deferred-rendering", "Forward & deferred rendering"),
          c("post-processing", "Post-processing"),
          c("global-illumination", "Global illumination"),
          c("ray-tracing", "Ray tracing")),
        CP("graphics-intermediate-projects", "Intermediate Project Ideas",
           "Build a small deferred renderer with shadows, PBR materials and post-processing, or a CPU path tracer.")]),
    ("Performance & Tools", [
        B("graphics-gpu-link", "GPU Architecture", "Core", "Taught in the GPU Programming branch.",
          L("gpu-architecture", "GPU Architecture")),
        B("graphics-debugging", "Graphics Debugging & Profiling", "Core", "Find why a frame is wrong or slow.",
          t("renderdoc", "RenderDoc"),
          t("nsight", "Nsight profilers"),
          c("draw-calls-batching", "Draw calls & batching"),
          c("culling-lod", "Culling & level of detail"))]),
    ("Going Further", [
        B("graphics-frontiers", "Frontiers in Rendering", "Optional", "Active areas of graphics research.",
          c("path-tracing", "Path tracing"),
          c("neural-rendering", "Neural rendering (NeRF, Gaussian splatting)"),
          PROCEDURAL),
        CP("graphics-advanced-projects", "Advanced Project Ideas",
           "Implement a recent rendering technique from a paper or talk in your renderer, and measure its cost.")]),
  ]))

# ---------- 4. Technical Art ----------
BRANCHES.append(dict(slug="technical-art", name="Technical Art", prefix="techart",
  notes=[
    "Art fundamentals and 3D modelling come first; technical artists must speak the artists' language.",
    "Shaders are shared with Graphics Programming, approached through node graphs first and code second.",
    "Rigging, animation and VFX each get a block, since technical artists support all of them.",
    "Pipeline tools and scripting (Python) are core, because automating artists' work is a large part of the job.",
    "Performance budgets are shared with Game Development: art has to run at frame rate."],
  stages=[
    ("Art & 3D Foundations", [
        B("art-fundamentals", "Art Fundamentals", "Core", "The visual basics every artist uses.",
          c("color-composition", "Color & composition"),
          c("form-lighting-art", "Form, light & shadow")),
        B("3d-content-creation", "3D Content Creation", "Core", "Make game-ready 3D assets.",
          c("3d-modeling-basics", "3D modelling basics"),
          c("uv-texturing", "UV unwrapping & texturing"),
          c("pbr-materials", "PBR materials")),
        B("dcc-tools", "Content Creation Tools", "Choice", "The main tools for creating assets.",
          t("blender", "Blender", "Recommended"),
          t("maya-3dsmax", "Maya / 3ds Max", "Alternative"),
          t("substance-3d", "Substance 3D Painter & Designer"),
          t("houdini", "Houdini", "Optional"))]),
    ("In the Engine", [
        GAME_ENGINE, SHADERS,
        CP("techart-beginner-projects", "Beginner Project Ideas",
           "Model, texture and import a prop into an engine, then write a shader for it (e.g. dissolve or wetness).")]),
    ("Animation & Effects", [
        B("rigging-animation", "Rigging & Animation", "Core", "Make characters move.",
          c("rigging-skinning", "Rigging & skinning"),
          c("animation-pipelines", "Animation pipelines & retargeting")),
        B("vfx", "Real-Time VFX", "Core", "Fire, magic, smoke and impacts.",
          c("particle-systems", "Particle systems & VFX"),
          c("flipbooks-simulations", "Flipbooks & baked simulations")),
        CP("techart-intermediate-projects", "Intermediate Project Ideas",
           "Build a rigged, animated character with a set of real-time VFX, running at a stated frame rate in the engine.")]),
    ("Pipelines & Performance", [
        B("art-pipelines", "Pipelines & Tools", "Core", "Make artists faster with tools and automation.",
          c("asset-pipelines", "Asset pipelines & naming conventions"),
          t("python", "Python"),
          c("dcc-scripting", "Scripting content tools (Python in Blender or Maya)"),
          PROCEDURAL),
        GAME_PERF,
        B("art-budgets", "Art Budgets", "Core", "Keep assets within technical limits.",
          c("texture-poly-budgets", "Texture & polygon budgets"),
          c("shader-complexity", "Shader complexity & overdraw")),
        CP("techart-advanced-projects", "Advanced Project Ideas",
           "Write a Python tool that automates an artist task (e.g. export and validation) and document how much time it saves.")]),
  ]))

SHELF = dict(number=10, dir="10-games-and-graphics", name="Games & Graphics", branches=BRANCHES)
