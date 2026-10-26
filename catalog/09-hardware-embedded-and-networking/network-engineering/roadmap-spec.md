# Network Engineering Roadmap

*Shelf 9: Hardware, Embedded & Networking · branch `network-engineering` · prefix `neteng`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Network fundamentals come first and are shared with Telecommunications.
- Switching comes before routing, as packets cross the local network before they cross networks.
- Labs with Packet Tracer or GNS3 appear early, because networking is learned by building networks.
- Network automation is core, not optional: modern network teams manage devices with code.
- Data centre and cloud networking close the path, since that is where much networking work now happens.

---

## Stage 1: Foundations

### Parent Block: Network Fundamentals
- **Block ID:** `block-network-fundamentals`
- **Type:** Core
- **Description:** The layers and addressing every network is built on.
- **Shared with:** telecom
- **Sub-blocks:**
  - `OSI & TCP/IP models` | **Sub-block ID:** `concept-osi-tcpip-models` | **Status:** Required | **Shared with:** 15 other branches
  - `IP addressing, subnets & routing` | **Sub-block ID:** `concept-ip-addressing-routing` | **Status:** Required | **Shared with:** 15 other branches
  - `Subnetting & IPv6` | **Sub-block ID:** `concept-subnetting-ipv6` | **Status:** Required | **Shared with:** 1 other branch
  - `Ethernet & switching basics` | **Sub-block ID:** `concept-ethernet-switching` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Packet Analysis
- **Block ID:** `block-packet-analysis`
- **Type:** Core
- **Description:** See exactly what is crossing the network.
- **Shared with:** pentest, soc, netsec, ot
- **Sub-blocks:**
  - `Wireshark` | **Sub-block ID:** `tool-wireshark` | **Status:** Required | **Shared with:** 5 other branches
  - `tcpdump` | **Sub-block ID:** `tool-tcpdump` | **Status:** Required | **Shared with:** 4 other branches
  - `Common protocols on the wire (HTTP, DNS, SMTP, SSH)` | **Sub-block ID:** `concept-common-protocols` | **Status:** Required | **Shared with:** 4 other branches
  - `Reading packet captures` | **Sub-block ID:** `concept-reading-pcaps` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Network Labs & Devices
- **Block ID:** `block-network-labs`
- **Type:** Core
- **Description:** Practise on real and simulated network gear.
- **Sub-blocks:**
  - `Packet Tracer / GNS3` | **Sub-block ID:** `tool-packet-tracer-gns3` | **Status:** Recommended
  - `Cisco IOS` | **Sub-block ID:** `tool-cisco-ios` | **Status:** Required
  - `Juniper / Arista` | **Sub-block ID:** `tool-juniper-arista` | **Status:** Optional

---

## Stage 2: Switching & Routing

### Parent Block: Switching
- **Block ID:** `block-switching`
- **Type:** Core
- **Description:** Connect devices inside a network.
- **Sub-blocks:**
  - `VLANs & trunking` | **Sub-block ID:** `concept-vlans-trunking` | **Status:** Required
  - `Spanning Tree Protocol` | **Sub-block ID:** `concept-spanning-tree` | **Status:** Required
  - `Link aggregation` | **Sub-block ID:** `concept-link-aggregation` | **Status:** Required

### Parent Block: Routing
- **Block ID:** `block-routing`
- **Type:** Core
- **Description:** Connect networks to each other.
- **Sub-blocks:**
  - `Static routing` | **Sub-block ID:** `concept-static-routing` | **Status:** Required
  - `OSPF` | **Sub-block ID:** `concept-ospf` | **Status:** Required
  - `BGP` | **Sub-block ID:** `concept-bgp` | **Status:** Required | **Shared with:** 1 other branch
  - `First-hop redundancy (HSRP, VRRP)` | **Sub-block ID:** `concept-first-hop-redundancy` | **Status:** Required

### Parent Block: Network Services
- **Block ID:** `block-network-services`
- **Type:** Core
- **Description:** The services that make networks usable.
- **Sub-blocks:**
  - `DHCP & DNS servers` | **Sub-block ID:** `concept-dhcp-dns-servers` | **Status:** Required | **Shared with:** 1 other branch
  - `NAT` | **Sub-block ID:** `concept-nat` | **Status:** Required
  - `QoS` | **Sub-block ID:** `concept-qos` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-neteng-beginner-projects`
- **Type:** Checkpoint
- **Description:** Design and build a small office network in Packet Tracer: VLANs, inter-VLAN routing, DHCP and NAT to the internet.

---

## Stage 3: Security, Wireless & Monitoring

### Parent Block: Securing the Network
- **Block ID:** `block-network-security-neteng`
- **Type:** Core
- **Description:** Control and protect traffic.
- **Sub-blocks:**
  - `Access control lists` | **Sub-block ID:** `concept-acls` | **Status:** Required
  - `Firewalls & security groups` | **Sub-block ID:** `concept-firewalls-security-groups` | **Status:** Required | **Shared with:** 13 other branches
  - `VPNs & virtual private clouds` | **Sub-block ID:** `concept-vpn-vpc` | **Status:** Required | **Shared with:** 13 other branches
  - `Network segmentation` | **Sub-block ID:** `concept-network-segmentation` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Wireless Networking
- **Block ID:** `block-wireless-networking`
- **Type:** Core
- **Description:** Design reliable Wi-Fi.
- **Sub-blocks:**
  - `Wi-Fi standards & design` | **Sub-block ID:** `concept-wifi-standards-design` | **Status:** Required
  - `Wireless controllers & roaming` | **Sub-block ID:** `concept-wireless-controllers` | **Status:** Required

### Parent Block: Network Monitoring
- **Block ID:** `block-network-monitoring`
- **Type:** Core
- **Description:** Know the network's health at all times.
- **Sub-blocks:**
  - `SNMP` | **Sub-block ID:** `concept-snmp` | **Status:** Required
  - `NetFlow & network monitoring` | **Sub-block ID:** `concept-netflow-monitoring` | **Status:** Required | **Shared with:** 1 other branch
  - `Network troubleshooting (ping, dig, curl, traceroute)` | **Sub-block ID:** `concept-network-troubleshooting` | **Status:** Required | **Shared with:** 13 other branches

---

## Stage 4: Automation & Modern Networks

### Parent Block: Network Automation
- **Block ID:** `block-network-automation`
- **Type:** Core
- **Description:** Manage networks with code.
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Netmiko / NAPALM` | **Sub-block ID:** `tool-netmiko-napalm` | **Status:** Required
  - `Ansible` | **Sub-block ID:** `tool-ansible` | **Status:** Required | **Shared with:** 2 other branches
  - `NETCONF, RESTCONF & YANG` | **Sub-block ID:** `concept-netconf-restconf-yang` | **Status:** Required

### Parent Block: SDN, Data Centre & Cloud Networking
- **Block ID:** `block-modern-networking`
- **Type:** Core
- **Description:** How large networks are built today.
- **Sub-blocks:**
  - `Software-defined networking (SDN)` | **Sub-block ID:** `concept-sdn` | **Status:** Required | **Shared with:** 1 other branch
  - `SD-WAN` | **Sub-block ID:** `concept-sd-wan` | **Status:** Required
  - `Spine-leaf data centre design` | **Sub-block ID:** `concept-spine-leaf` | **Status:** Required
  - `VXLAN & EVPN` | **Sub-block ID:** `concept-vxlan-evpn` | **Status:** Required
  - `Cloud networking (VPC, subnets, gateways)` | **Sub-block ID:** `concept-cloud-networking` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-neteng-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build a multi-site lab with OSPF and BGP, then manage all its device configurations from Git with Ansible.
