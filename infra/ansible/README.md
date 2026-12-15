# infra/ansible/

**9. tjedan.** Ansible playbook koji priprema okruženje: instalira potrebne pakete, postavlja konfiguraciju i podiže servise.

Playbook mora biti **idempotentan**: drugo pokretanje ne smije ništa mijenjati (`changed=0`).

```bash
ansible-playbook -i inventory.ini site.yml
```

&nbsp;

## Postupak dizanja infrastrukture:

U `root` direktoriju projekta podignite `Ubuntu` servere:

```bash
make server-up
```

```bash
cd infra/ansible
```

Provjeriti ako Ansible može doći do svih host-ova iz `inventory.ini`:

```bash
ansible all -m ping
```

Ako je sve uredu, možete pojedinačno pokretati playbook-ove:

```bash
ansible-playbook 01-nginx.yml
```

```bash
ansible-playbook 02-motd.yml
```

```bash
ansible-playbook 03-postgres.yml
```

Ili možete ih pokrenuti preko `full_site.yml`:

```bash
ansible-playbook full_site.yml
```

Pri prvom pokretanju bilo kojeg playbook-a trebaju vam doći `changed` na određenim `task`-ovima.

Na ponovnom pokretanju istih trebaju vam doći `ok`.

&nbsp;

Kada ste gotovi, vratite se u `root` direktorij projekta:

```bash
cd ../..
```

I zaustavite sve `Ubuntu` servere:

```bash
make server-down
```