---
description: |
    Set up Zabbix High Availability with clustered servers, shared DB, and Keepalived
    for VIP failover—ensuring zero-downtime monitoring.
tags: [expert]
---

# HA Setup

In this section, we will set up Zabbix in a High Availability (HA) configuration.
This native feature, introduced in Zabbix 6, is a crucial enhancement that ensures continued
monitoring even if a Zabbix server fails. With HA, when one Zabbix server goes down,
another can take over seamlessly.

For this guide, we will use two Zabbix servers and one database, but the setup allows
for adding more zabbix servers if necessary.

![HA-Setup](./ha-setup/ch01.10-HA-setup.png){ align=center }

_1.10 HA Setup_

It's important to note that Zabbix HA setup is straightforward, providing redundancy
without complex features like load balancing. Only one node will be an active node, 
all other nodes will be on standby. All standby Zabbix servers in the HA cluster will
monitor the active node through heartbeats using the shared database. It does not
require any additional clustering software or even firewall ports for the Zabbix
server itself. However, for the frontend, we will use Keepalived to provide a 
Virtual IP (VIP) for failover purposes.

Just as in our basic configuration, we will document key details for the servers
in this HA setup. Below is the list of servers and some place to add their
respective IP addresses for your convenience :

| Server          | IP Address |
| :-------------- | :--------- |
| Zabbix Server 1 |            |
| Zabbix Server 2 |            |
| Database        |            |
| Virtual IP      |            |

???+ note

    Our database (DB) in this setup is not configured for HA. Since it's not a
    Zabbix component, you will need to implement your own solution for database
    HA, such as an HA SAN or a database cluster setup. A DB cluster configuration
    is out of the scope of this guide and unrelated to Zabbix, so it will not be
    covered here.

---

## Installing the Database

Refer to the [_Zabbix components: Database_](database.md) chapter in
*The Zabbix Book: Fundamentals* for detailed instructions on setting up the
database. That chapter provides step-by-step guidance on installing either a
PostgreSQL or MariaDB database on a dedicated node running
Ubuntu, SUSE, or Rocky Linux. The same installation steps apply when configuring the
database for this setup.

---

## Installing the Zabbix cluster

Setting up a Zabbix cluster involves configuring multiple Zabbix servers to work
together, providing high availability. While the process is similar to setting up
a single Zabbix server, there are additional configuration steps required to
enable HA (High Availability).

Start by preparing the systems for- and installing Zabbix server on all systems 
by following the steps in the [_Preparing the server for Zabbix_](../ch00-getting-started/preparation.md) and
[_Installing Zabbix server_](zabbix-server.md) sections of the _Zabbix components_
chapter in *The Zabbix Book: Fundamentals*.

Do note that:

- you need to skip the database population step on all but the first Zabbix server as
  the database is shared between all Zabbix servers.
- you need to skip the enabling and starting of the zabbix-server service on all
  servers as we will start it later after the HA configuration is done.
- you make sure that all Zabbix servers can connect to the database server.
  For example, if you are using PostgreSQL, ensure that the `pg_hba.conf` file 
  is configured to allow connections from all Zabbix servers.
- all Zabbix servers should use the same database name, user, and password
  to connect to the database.
- all Zabbix servers should be of the same major version.

When all Zabbix servers are installed and configured to access the database,
we can proceed with the HA configuration.

---

### Configuring Zabbix Server 1

Add a new configuration file for the HA setup on the first Zabbix server:

!!! info "Add High Availability Zabbix server configuration"

    ``` bash
    sudo vi /etc/zabbix/zabbix_server.d/high-availability.conf
    ```

    Insert the following line into the configuration file to enable HA mode.

    ```ini
    HANodeName=zabbix1  # or choose a name you prefer
    ```

    Specify the frontend node address for failover scenarios:

    ```ini
    NodeAddress=<Zabbix server 1 ip>:10051
    ```

???+ warning

    The `NodeAddress` must match the IP or FQDN name of the Zabbix server node.
    Without this parameter the Zabbix front-end is unable to connect to the active
    node. The result will be that the frontend is unable to display the status
    the queue and other information.


---

### Configuring Zabbix Server 2

Repeat the configuration steps for the second Zabbix server. Adjust the `HANodeName`
and `NodeAddress` as necessary for this server.

???+ example "Zabbix server 2 HA configuration high-availability.conf"

    ```ini
    HANodeName=zabbix2  # or choose a name you prefer
    NodeAddress=<Zabbix server 2 ip>:10051
    ```

You can add more servers by repeating the same steps, ensuring each server has a unique
`HANodeName` and the correct `NodeAddress` set.

---

### Starting Zabbix Server

After configuring both servers, enable and start the zabbix-server service on each:

!!! info "Enable and start zabbix-server service"

    ```
    sudo systemctl enable zabbix-server --now
    ```

---

### Verifying the Configuration

Check the log files on both servers to ensure they have started correctly and
are operating in their respective HA modes.

On the first server:

!!! info "Check logs for HA messages"

    ``` bash
    sudo grep HA /var/log/zabbix/zabbix_server.log
    ```

In the system logs, you should observe the following entries, indicating the initialisation
of the High Availability (HA) manager:

???+ example "HA log messages on active node"

    ```shell-session
    localhost:~> sudo grep HA /var/log/zabbix/zabbix_server.log
    22597:20240309:155230.353 starting HA manager
    22597:20240309:155230.362 HA manager started in active mode
    ```

These log messages confirm that the HA manager process has started and has assumed
the active role. This means that the Zabbix instance is now the primary node in
the HA cluster, handling all monitoring operations. If a failover event occurs,
another standby node will take over based on the configured HA strategy.

Running the same command on the second server (and any additional nodes):

???+ example "HA log messages on standby node"

    ```shell-session
    localhost:~> sudo grep HA /var/log/zabbix/zabbix_server.log
    22304:20240309:155331.163 starting HA manager
    22304:20240309:155331.174 HA manager started in standby mode
    ```

These messages confirm that the HA manager process was invoked and
successfully launched in standby mode. This suggests that the node is operational
but not currently acting as the active HA instance, awaiting further state transitions
based on the configured HA strategy.

At this stage, your Zabbix cluster is successfully configured for High Availability
(HA). The system logs confirm that the HA manager has been initialised and is running
in standby mode, indicating that failover mechanisms are in place. This setup ensures
uninterrupted monitoring, even in the event of a server failure, by allowing automatic
role transitions based on the HA configuration.

---

## Installing the frontend

Before proceeding with the installation and configuration of the web server, it
is essential to install some sort of clustering software or use a load-balancer
in front of the Zabbix frontends to be able to have a shared Virtual IP (VIP).

???+ note
    There are several options available for clustering software and load-balancers,
    including Pacemaker, Corosync, HAProxy, F5 Big-Ip, Citrix NetScaler, and various cloud
    load balancers. Each of these solutions offers a range of features and capabilities
    beyond just providing a VIP for failover purposes. But for the purpose of this guide,
    we will focus on a minimalistic approach to achieve high availability for the Zabbix
    frontend using Keepalived.

Keepalived is like a helper that makes sure one computer takes over if another
one stops working. It gives them a shared magic IP address so users don't notice
when a server fails. If the main one breaks, the backup jumps in right away by
taking over the IP.

Keepalived is a minimal type of clustering software that enables the use of 
a (VIP) for frontend services, ensuring seamless failover and service continuity.

!!! warning "High Availability on SUSE Linux Enterprise Server (SLES)"

    On SUSE Linux Enterprise Server (SLES), Keepalived is not included in the
    default subscription hence unavailable in the default repositories.

    To be able to install and use Keepalived on SLES in a supported way, you
    will need to obtain the additional 'SUSE Linux Enterprise High Availability
    Extension' subscription (SLE HA). This subscription provides access to the necessary
    packages and updates required for Keepalived and other high availability
    components.
    After obtaining the subscription, you can enable the appropriate
    repositories and proceed with the installation of Keepalived as outlined
    in this guide:

    ```bash
    SUSEConnect -p sle-ha/16/x86_64 -r ADDITIONAL_REGCODE
    ```
    Where `ADDITIONAL_REGCODE` is the registration code provided with your
    'SUSE Linux Enterprise High Availability Extension' subscription.

---

### Setting up keepalived

On all Servers that will host the Zabbix fronted we have to install keepalived.
As mentioned before, this can be done on separate servers to split up the server 
and frontend roles, but in this guide we will install keepalived on both Zabbix
servers to ensure high availability of both the frontend and the server.

!!! info "Install keepalived"

    Red Hat-based
    ```bash
    dnf install keepalived
    ```

    SUSE
    ```bash
    zypper install keepalived
    ```

    Ubuntu
    ```bash
    sudo apt install keepalived
    ```

Next, we need to modify the Keepalived configuration on all servers. While the
configurations will be similar, each server requires slight adjustments. We will
begin with Server 1. To edit the Keepalived configuration file, use the following
command:

!!! info "Edit the keepalived config"

    ```bash
    sudo vi /etc/keepalived/keepalived.conf
    ```

If the file contains any existing content, it should be cleared and replaced
with the following lines:

!!! info ""

    ```
    vrrp_track_process track_nginx {
        process nginx
        weight 10
    }

    vrrp_instance VI_1 {
        state MASTER
        interface enp0s1
        virtual_router_id 51
        priority 244
        advert_int 1
        authentication {
            auth_type PASS
            auth_pass 12345
        }
        virtual_ipaddress {
            xxx.xxx.xxx.xxx
        }
        track_process {
             track_nginx
          }
    }
    ```

???+ warning

    Replace `enp0s1` with the interface name of your machine and replace the `password`
    with something secure. For the `virtual_ipaddress` use a free IP from your network.
    This will be used as our VIP.

We can now do the same modification on our second or any subsequent Zabbix server. 
Delete again everything in the `/etc/keepalived/keepalived.conf` file like we did 
before and replace it with following lines:

!!! info ""

    ```
    vrrp_track_process track_nginx {
          process nginx
          weight 10
    }

    vrrp_instance VI_1 {
        state BACKUP
        interface enp0s1
        virtual_router_id 51
        priority 243
        advert_int 1
        authentication {
            auth_type PASS
            auth_pass 12345
        }
        virtual_ipaddress {
           xxx.xxx.xxx.xxx
        }
        track_process {
             track_nginx
          }
    }
    ```

Just as with our 1st Zabbix server, replace `enp0s1` with the interface name of
your machine and replace the `password` with your password and fill in the
`virtual_ipaddress` as done before.

Make sure that the firewall allows Keepalived traffic on all servers. The VRRP
protocol is different than the standard IP protocol and uses multicast address
`224.0.0.18`. Therefore, we need to explicitly allow this traffic through the 
firewall. Perform the following commands on all servers:

!!! info "Allow keepalived traffic through the firewall"

    Red Hat-based / SUSE
    ```bash
    firewall-cmd --add-rich-rule='rule protocol value="vrrp" accept' --permanent
    firewall-cmd --reload
    ```

    Ubuntu
    ```bash
    sudo ufw allow to 224.0.0.18 comment 'keepalived multicast'
    ```

This ends the configuration of Keepalived. We can now continue adapting the frontend.

---

### Install and configure the frontend

Install the Zabbix frontend on all Zabbix servers, part of the cluster by
following the steps outlined in the [_Installing the frontend_](zabbix-frontend.md)
section in *The Zabbix Book: Fundamentals*.

???+ warning

    Ubuntu users need to use the VIP in the setup of Nginx, together with the local
    IP in the listen directive of the config.

???+ note

    Don't forget to configure both front-ends. Also this is a new setup. Keep in
    mind that with an existing setup we need to comment out the lines  `$ZBX_SERVER`
    and `$ZBX_SERVER_PORT` in `/etc/zabbix/web/zabbix.conf.php`. Our frontend 
    will check what node is active by reading the node table in the database.


You can verify which node is active by querying the `ha_node` table in the
Zabbix database. This table contains information about all nodes in the HA
cluster, including their status. To check the status of the nodes, you can run
the following SQL query:

!!! info ""

    ```sql
    select * from ha_node;

    ```

???+ example "Check the ha_node table in a PostgreSQL database"

    ```psql
    zabbix=> select * from ha_node;
             ha_nodeid         |  name   |   address       | port  | lastaccess | status |       ha_sessionid
    ---------------------------+---------+-----------------+-------+------------+--------+---------------------------
     cm8agwr2b0001h6kzzsv19ng6 | zabbix1 | xxx.xxx.xxx.xxx | 10051 | 1742133911 |      0 | cm8apvb0c0000jkkzx1ojuhst
     cm8agyv830001ell0m2nq5o6n | zabbix2 | localhost       | 10051 | 1742133911 |      3 | cm8ap7b8u0000jil0845p0w51
    (2 rows)
    ```

In this instance, the node `zabbix2` is identified as the active node, as indicated
by its status value of `3`, which designates an active state. The possible status
values are as follows:

- `0` – Multiple nodes can remain in standby mode.
- `1` – A previously detected node has been shut down.
- `2` – A node was previously detected but became unavailable without a proper shutdown.
- `3` – The node is currently active.

This classification allows for effective monitoring and state management within the
cluster.

Once the frontend is installed on all servers, we need to start and enable
the Keepalived service to ensure it starts automatically on boot and begins
managing the VIP:

!!! info "Start and enable keepalived"

    ```bash
    sudo systemctl enable keepalived nginx --now
    ```


---

### Verify the correct working

To verify that the setup is functioning correctly, access your Zabbix server
using the Virtual IP (VIP). Navigate to `Reports` | `System Information` in the menu.
At the bottom of the page, you should see a list of servers, with at least one
marked as active. The number of servers displayed will depend on the total configured
in your HA setup.

![1st active frontend](ha-setup/ch01.11-HA-check1.png){ align=center }

_1.11 verify HA_

Shut down or reboot the active frontend server and observe that the Zabbix frontend
remains accessible. Upon reloading the page, you will notice that the other frontend
server has taken over as the active instance, ensuring an almost seamless failover
and high availability.

![2nd active frontend](ha-setup/ch01.12-HA-check2.png){ align=center }

_1.12 verify HA_

In addition to monitoring the status of HA nodes, Zabbix provides several runtime
commands that allow administrators to manage failover settings and remove inactive
nodes dynamically.

One such command is:

!!! info ""

    ```bash
    zabbix_server -R ha_set_failover_delay=10m
    ```

This command adjusts the failover delay, which defines how long Zabbix waits before
promoting a standby node to active status. The delay can be set within a range of
**10 seconds** to **15 minutes**.

To remove a node that is either **stopped** or **unreachable**, the following
runtime command must be used:

!!! info ""

    ```bash
    sudo zabbix_server -R ha_remove_node=zabbix1
    ```

Executing this command removes the node from the HA cluster. Upon successful
removal, the output confirms the action:

!!! example "Removal of a node"

    ```shell-session
    localhost:~ # zabbix_server -R ha_remove_node=zabbix1
    Removed node "zabbix1" with ID "cm8agwr2b0001h6kzzsv19ng6"
    ```

If the removed node becomes available again, it can be added back automatically
when it reconnects to the cluster. These runtime commands provide flexibility for
managing high availability in Zabbix without requiring a full restart of the
`zabbix_server` process.

---

## Conclusion

In this chapter, we have successfully set up a high-availability (HA) Zabbix
environment by configuring both the Zabbix server and frontend for redundancy.
We first established HA for the Zabbix server, ensuring that monitoring services
remain available even in the event of a failure. Next, we focused on the frontend,
implementing a Virtual IP (VIP) with Keepalived to provide seamless failover and
continuous accessibility.

Additionally, we configured the firewall to allow Keepalived traffic and ensured
that the service starts automatically after a reboot. With this setup, the Zabbix
frontend can dynamically switch between servers, minimising downtime and improving
reliability.

While database HA is an important consideration, it falls outside the scope of
this setup. However, this foundation provides a robust starting point for building
a resilient monitoring infrastructure that can be further enhanced as needed.

---

## Questions

1. What is Zabbix High Availability (HA), and why is it important?
2. How does Zabbix determine which node is active in an HA setup?
3. Can multiple Zabbix nodes be active simultaneously in an HA cluster? Why or
   why not?
4. What configuration file(s) are required to enable HA in Zabbix?

---

## Useful URLs

- <https://www.redhat.com/sysadmin/advanced-keepalived>
- <https://keepalived.readthedocs.io/en/latest/introduction.html>
- <https://www.zabbix.com/documentation/8.0/en/manual/concepts/server/ha>
