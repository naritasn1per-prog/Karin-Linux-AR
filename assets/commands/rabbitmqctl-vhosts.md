# TAGLINE

Manage RabbitMQ virtual hosts

# TLDR

**List virtual hosts**

```rabbitmqctl list_vhosts```

**إضافة مضيف ظاهري**

```rabbitmqctl add_vhost [vhost_name]```

**احذف المضيف الظاهري**

```rabbitmqctl delete_vhost [vhost_name]```

**Set vhost limits**

```rabbitmqctl set_vhost_limits -p [vhost] '{"max-queues":100}'```

# SYNOPSIS

**rabbitmqctl** _vhost_command_ [_options_]

# PARAMETERS

**list_vhosts**
> قائمة بجميع المضيفين الظاهري.

**add_vhost** _name_
> إنشاء مضيف ظاهري.

**delete_vhost** _name_
> إزالة المضيف الظاهري.

**set_vhost_limits** _json_
> تعيين حدود الموارد.

**clear_vhost_limits**
> Remove limits.

**-p** _vhost_
> Target virtual host.

# DESCRIPTION

**rabbitmqctl** vhost commands manage RabbitMQ virtual hosts. Virtual hosts provide logical separation for queues, exchanges, and permissions. Part of RabbitMQ server management.

# INSTALL

```dnf: sudo dnf install rabbitmq-server```

```apk: sudo apk add rabbitmq-server```

```zypper: sudo zypper install rabbitmq-server```

```nix: nix profile install nixpkgs#rabbitmq-server```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[rabbitmqctl](/man/rabbitmqctl)(1), [rabbitmqctl-users](/man/rabbitmqctl-users)(1)

