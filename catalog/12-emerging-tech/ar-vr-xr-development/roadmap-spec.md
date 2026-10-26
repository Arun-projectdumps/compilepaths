# AR / VR / XR Development Roadmap

*Shelf 12: Emerging Tech · branch `ar-vr-xr-development` · prefix `xr`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- XR fundamentals (presence, comfort, hardware) come first, because comfort problems make users quit within minutes.
- 3D maths and engine skills are shared with the Games shelf.
- Interaction design is a full block; XR input (hands, controllers, gaze) has few established patterns yet.
- OpenXR is core so apps are not locked to one headset.
- Performance closes the path: XR needs a high, steady frame rate to avoid motion sickness.

---

## Stage 1: Foundations

### Parent Block: XR Fundamentals
- **Block ID:** `block-xr-fundamentals`
- **Type:** Core
- **Description:** What AR, VR and mixed reality are and how they feel.
- **Sub-blocks:**
  - `AR vs VR vs mixed reality` | **Sub-block ID:** `concept-ar-vr-mr` | **Status:** Required
  - `Headsets & tracking` | **Sub-block ID:** `concept-xr-hardware-tracking` | **Status:** Required
  - `Presence & motion comfort` | **Sub-block ID:** `concept-presence-comfort` | **Status:** Required

### Parent Block: Math for Games & Graphics
- **Block ID:** `block-game-math`
- **Type:** Core
- **Description:** The maths that moves and draws everything on screen.
- **Shared with:** gamedev, graphics
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `Vectors & trigonometry` | **Sub-block ID:** `concept-vectors-trigonometry` | **Status:** Required | **Shared with:** 2 other branches
  - `3D transformations & coordinate spaces` | **Sub-block ID:** `concept-transformations-3d` | **Status:** Required | **Shared with:** 4 other branches
  - `Quaternions & rotations` | **Sub-block ID:** `concept-quaternions` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 2: Building XR Apps

### Parent Block: XR Platform
- **Block ID:** `block-xr-engine`
- **Type:** Choice
- **Description:** Where you build XR experiences.
- **Sub-blocks:**
  - `Unity` | **Sub-block ID:** `tool-unity` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Unreal Engine` | **Sub-block ID:** `tool-unreal-engine` | **Status:** Alternative | **Shared with:** 3 other branches
  - `WebXR` | **Sub-block ID:** `tool-webxr` | **Status:** Alternative

### Parent Block: XR SDKs
- **Block ID:** `block-xr-sdks`
- **Type:** Core
- **Description:** The device and platform SDKs.
- **Sub-blocks:**
  - `OpenXR` | **Sub-block ID:** `tool-openxr` | **Status:** Required
  - `Meta XR SDK` | **Sub-block ID:** `tool-meta-xr-sdk` | **Status:** Required
  - `ARKit / ARCore` | **Sub-block ID:** `tool-arkit-arcore` | **Status:** Required
  - `visionOS` | **Sub-block ID:** `tool-visionos` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: 3D Content for XR
- **Block ID:** `block-3d-for-xr`
- **Type:** Core
- **Description:** Scenes and assets that hold up in a headset.
- **Sub-blocks:**
  - `3D scenes, cameras & lighting` | **Sub-block ID:** `concept-3d-scenes-cameras` | **Status:** Required | **Shared with:** 1 other branch
  - `Importing 3D assets` | **Sub-block ID:** `concept-importing-3d-assets` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-xr-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a VR room you can walk around and grab objects in, or an AR app that places a 3D model on a table.

---

## Stage 3: Interaction & Spatial Computing

### Parent Block: XR Interaction Design
- **Block ID:** `block-xr-interaction`
- **Type:** Core
- **Description:** Let people interact naturally in 3D.
- **Sub-blocks:**
  - `Hand & controller interaction` | **Sub-block ID:** `concept-hand-controller-input` | **Status:** Required
  - `Spatial UI design` | **Sub-block ID:** `concept-spatial-ui` | **Status:** Required
  - `Locomotion` | **Sub-block ID:** `concept-locomotion` | **Status:** Required

### Parent Block: Spatial Computing
- **Block ID:** `block-spatial-computing`
- **Type:** Core
- **Description:** Blend digital content with the real world.
- **Sub-blocks:**
  - `Scene understanding & anchors` | **Sub-block ID:** `concept-scene-understanding` | **Status:** Required
  - `Passthrough & mixed reality` | **Sub-block ID:** `concept-passthrough-mr` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-xr-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a mixed-reality app that understands the room and lets users place and resize content with their hands.

---

## Stage 4: Shipping XR

### Parent Block: XR Performance
- **Block ID:** `block-xr-performance`
- **Type:** Core
- **Description:** Hit the frame rate XR demands.
- **Sub-blocks:**
  - `Frame rate & latency for XR` | **Sub-block ID:** `concept-xr-frame-rate` | **Status:** Required
  - `Culling & level of detail` | **Sub-block ID:** `concept-culling-lod` | **Status:** Required | **Shared with:** 3 other branches
  - `Draw calls & batching` | **Sub-block ID:** `concept-draw-calls-batching` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-xr-advanced-projects`
- **Type:** Checkpoint
- **Description:** Publish an XR app to a headset store or as a WebXR site, with comfort settings and a stable frame rate.
