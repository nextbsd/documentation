<!-- Made from Network settings's help book by tools/import-help.py. Edit the book, not this page. -->

# Network settings

## Network settings

Network shows how this computer connects, and sets its addresses and its name. Each way of connecting, such as Ethernet or WLAN, is a **service**, listed at the left with a light for its status. Click one to see it at the right.

::::{only} html
![The Network settings window](../images/help/network-network-window-dark.png)
::::

::::{only} latex
![The Network settings window](../images/help/network-network-window-light.png)
::::

**Status** says in a word and a sentence what the service is doing, such as **Connected** with its IP address, **Cable Unplugged** or **Not Connected**.

**The computer's name**

**Computer Name** is the name other people see. **Local Hostname** is how computers on your local network reach this one, as *name*.local. It can have letters, digits and hyphens, but not at either end.

**Apply and Revert**

Changes to the addresses and names wait until you click **Apply**. Applying needs an administrator: click the lock at the bottom left, or Network asks when you apply. **Revert** forgets the changes you haven't applied. If you close the window with changes not applied, Network asks whether to apply them.

## Joining a WLAN network

Select the WLAN service. **Network Name** shows the network you're on, and below it the networks nearby, with their signal and a lock when they need a password. Choose one to join it; Network asks for the password when there is one. Joining WLAN needs no administrator.

::::{only} html
![The Network window with WLAN selected and the Network Name list open: five networks, each with its signal, and a lock beside the secured ones](../images/wlan-network-dark.png)
::::

::::{only} latex
![The Network window with WLAN selected and the Network Name list open: five networks, each with its signal, and a lock beside the secured ones](../images/wlan-network-light.png)
::::

- **Join Other Network…** joins a network that isn't listed. Type its name and choose its security: None, WPA/WPA2/WPA3 Personal, or WPA/WPA2 Enterprise. A Personal network's password is 8 to 63 characters.
- For an **Enterprise** network, as at work or a university, choose the authentication your network uses (PEAP, TTLS, or TLS with a certificate) and type your user name and password. Give the **Server Name** or a **CA Certificate** so Network can check it is talking to the real network.
- **Disconnect** leaves the network. WLAN doesn't join it again by itself until you choose it.
- **Show WLAN status in Dock** puts the WLAN status in the Dock. Its menu has **Open Network Settings…** to come back here.

::::{only} html
![The menu of the Dock's WLAN item: Disconnect from Home, the networks nearby with Home ticked, Scan Again and Open Network Settings](../images/wlan-dock-dark.png)
::::

::::{only} latex
![The menu of the Dock's WLAN item: Disconnect from Home, the networks nearby with Home ticked, Scan Again and Open Network Settings](../images/wlan-dock-light.png)
::::

::::{only} html
![Join a WLAN Network: the network name, its security and the password](../images/wlan-join-dark.png)
::::

::::{only} latex
![Join a WLAN Network: the network name, its security and the password](../images/wlan-join-light.png)
::::

::::{only} html
![Join a WLAN Network with WPA/WPA2 Enterprise chosen: the authentication, the user name and password, the server name and the CA certificate](../images/wlan-enterprise-dark.png)
::::

::::{only} latex
![Join a WLAN Network with WPA/WPA2 Enterprise chosen: the authentication, the user name and password, the server name and the CA certificate](../images/wlan-enterprise-light.png)
::::

:::{important}
Choosing **Don't check the server** lets anyone who uses the network's name collect your password. Use it only if you must.
:::

## Addresses and DNS

Most networks give the computer its address by themselves, and you needn't change anything. The **TCP/IP** tab is for when you must.

- **Configure IPv4**: **Using DHCP** (the network gives the address), **Using DHCP with manual address**, or **Manually**, where you type the IPv4 address, subnet mask and router.
- **Configure IPv6**: **Automatically**, **Manually** with an address, prefix length and router, or **Link-local only**.
- **DNS Servers** and **Search Domains**: leave them empty to use what DHCP gives. Separate several with commas or spaces, up to eight of each. The line below shows what's in use now.

::::{only} html
![The DNS tab: the DNS servers and search domains, with the ones in use now below them](../images/network-dns-dark.png)
::::

::::{only} latex
![The DNS tab: the DNS servers and search domains, with the ones in use now below them](../images/network-dns-light.png)
::::

Click **Apply** to use the new settings.

The **Hardware** tab shows the service's interface, its type and its hardware (MAC) address, and for WLAN the network, channel, signal and security.

::::{only} html
![The Hardware tab: the service's interface, its type and its hardware address](../images/network-hardware-dark.png)
::::

::::{only} latex
![The Hardware tab: the service's interface, its type and its hardware address](../images/network-hardware-light.png)
::::

## If something doesn't work

- **Cable Unplugged**: check the Ethernet cable at both ends.
- **Self-Assigned IP** or **No IP Address**: the computer is connected but the network hasn't given it an address. Check the router, or set the address by hand.
- **Not Configured**: the service has IPv4 and IPv6 both turned off. Choose a setting in the TCP/IP tab and apply.
- **There are no network services**: no network interface has appeared yet. Services are made when one does.
- **Couldn't join** a WLAN network: the message says why. **WLAN isn't available: wland isn't running** means the system's WLAN service has stopped.
- When a setting you typed isn't right, such as an address in the wrong form, Network says which before it applies anything.
