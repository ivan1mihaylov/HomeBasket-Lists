<img src="docs/icon.png" alt="HomeBasket Lists" width="96" align="right">

# HomeBasket Lists

Shopping lists for Home Assistant that stay in step with the built-in to-do
lists, and know what HomeBasket knows about each product.

<p><img src="docs/list.png" alt="The card" width="46%"></p>

The lists live in this integration, not as Home Assistant to-do entities, so
they can hold what a to-do item cannot: a shop, a quantity, a type, a link to a
HomeBasket product. They are still spoken to like the built-in lists, and they
still stay in step with them.

Each list gets one entity, `sensor.<list>_open_items`, counting what is left —
handy for badges and zone automations. The lists can also remind you at the
shop by themselves, read themselves out to a voice assistant, and carry a photo
of anything HomeBasket has no picture for.

## The parts

Each part is installed separately; **Needs** says what it cannot work without. Mealie is the recipe manager, not one of these parts.

| | What it is | Needs |
| --- | --- | --- |
| **[HomeBasket](https://github.com/ivan1mihaylov/HomeBasket)** | Scanning, and the products it learns: names, barcodes, pictures, everything the databases know. | Nothing else. Puts scans on a HomeBasket Lists list when that is installed, otherwise on a to-do list. |
| **[HomeBasket Card](https://github.com/ivan1mihaylov/HomeBasket-Card)** | Scanning with a phone, for when there is no scanner on a shelf — and the place to look after the products themselves. | **HomeBasket** (required). |
| **HomeBasket Lists** | This: shopping lists and tasks, using what HomeBasket knows. | Nothing else. HomeBasket is optional: with it, items get products and pictures, and a list can scan. |
| **[Mealie Discover](https://github.com/ivan1mihaylov/Mealie-Discover)** | Finds recipes on the web and adds them to Mealie. | **Mealie** (required), and at least one of SearXNG, a YouTube key or Social to Mealie. |
| **[Mealie Planner](https://github.com/ivan1mihaylov/Mealie-Planner)** | Plans the week in Mealie from your rules and the Lidl, Kaufland and Billa offers, and lists the week's products by shop. | **Mealie** (required). HomeBasket Lists is optional, for putting the products on a list; AI is optional. |

Scanning from a list is the same scan as any other: HomeBasket remembers the
product, and it turns up in the HomeBasket card's recent scans as well.

## Languages

**Bulgarian and English.** The integration's own interface, the dashboard card,
the Assist phrases and the answers spoken back all exist in both, and follow the
language of the person using them — the card takes Home Assistant's language
unless its `language` option says otherwise, and a voice answer comes back in
the language it was asked in. Anything else falls back to English.

The examples below are in English; every one of them has a Bulgarian
counterpart, written into `custom_sentences/bg/` next to the English ones.

## Installation

### Marketplace (custom repository)

Since Home Assistant 2026.11, HACS is part of Home Assistant as the
**Marketplace**. Home Assistant 2026.12.2 or later is recommended: earlier
versions use a JSON library with critical security flaws.

1. **Settings → Marketplace** → add
   `https://github.com/ivan1mihaylov/HomeBasket-Lists` as a custom repository of
   type **Integration**. Custom repositories need the Marketplace connected to
   GitHub. With HACS on an older Home Assistant: HACS → ⋮ → **Custom
   repositories**, the same URL, type **Integration**.
2. Install, then restart Home Assistant
3. **Settings → Devices & Services → Add Integration → HomeBasket Lists**

The dashboard card comes with the integration — there is no second download and
no Lovelace resource to add. Add it to a dashboard with **Add card → HomeBasket
Lists**.

### Manual

Copy `custom_components/homebasket_lists` into `config/custom_components/` and
restart Home Assistant.

## Lists

One config entry is one list, so **Add entry** on the integration creates
another. Each list has:

| Setting | Meaning |
| --- | --- |
| **Keep in sync with** | Built-in to-do lists this one mirrors, in both directions. Any number of them. |
| **Shops** | Zones that count as shops. An item can be assigned one. |
| **Kinds of item** | Which kinds this list allows: groceries, products, tasks. All three lets each item decide; one makes the whole list that kind. |
| **Something that is already on the list** | Add to its quantity (default), keep the one that is there, or add a second line. |
| **Recognise HomeBasket products** | Match item names against HomeBasket, so the card can show pictures and categories. |
| **Remind me at the shop** | Notify the phone that reported the arrival when someone reaches one of the shops. |
| **Who to follow** | The people or device trackers watched for arrivals. Empty means everyone in the house. |
| **Stay in the shop for** | Minutes before the reminder is sent, so driving past says nothing. |
| **Then stay quiet for** | Minutes before the same shop may remind the same person again. |
| **Include items with no shop** | Put what can be bought anywhere on every shop's reminder. |
| **One zone picker per shop category** | Groceries, bakery, greengrocer, butcher, cosmetics, pharmacy, pet shop, building supplies — each can name the zones it is worth a reminder in. Empty means everywhere. |
| **Notify service to fall back on** | Used when the arriving device has no app of its own. |

To rename a list, use Home Assistant's own **⋮ → Rename** on the list's entry:
the new name is used everywhere at once — the card, Assist, the reminders. Two
lists cannot share a name, whatever the case: "Пазар" and "пазар" could not be
told apart by voice.

### The three kinds

An item is a **grocery**, a **product** or a **task** — or none of those, a
plain line with a name and a note. Groceries and products are both bought, so
both are counted, both take a shop and both answer *what do I need to buy*.
What each carries afterwards is what tells them apart:

| Kind | What it has |
| --- | --- |
| **Grocery** | Quantity and unit, shop, shop category |
| **Product** | The same, plus a **link** to where it comes from |
| **Task** | Deadline, how long it takes, the tools it needs |

Neither of the two carries a date. This is a list of what to buy, not a record
of what is in the cupboard.

Something to buy lands as **one of it**, counted in pieces in the language Home
Assistant is in, whenever nobody said otherwise — a scan, a line typed here, one
adopted from a to-do list, an action, a voice assistant. Only what is missing is
filled in: "2 kg" stays two kilograms, and a unit on its own means one of that.
A task has nothing to count.

A scan picks the kind by itself: HomeBasket knows which database knew the
barcode — Open Food Facts, Open Beauty Facts, Open Pet Food Facts or Open
Products Facts — and the item lands as the right kind. A list buys two kinds
where HomeBasket knows four, so what the cat eats is a grocery and a shampoo is
a product. An item added by name that matches a product HomeBasket knows is
typed the same way.

A list set to **Tasks** only turns everything that lands on it into a task, and
one set to **Groceries** only into a grocery — whether it came from the card, an
action, a voice assistant or a linked to-do list. Allowing two of the three is
just as good: a shopping list that takes groceries and products turns a task
into a grocery and leaves the rest alone. Changing the setting converts what is
already on the list, and a list fixed to one kind stops showing the kind field,
since there is nothing left to choose.

Lists made before this existed are brought over on the first start: what was a
"product" becomes a grocery, and a list that took products takes both. Anything
that was not food is two taps to put right.

## How the sync works

Our list is the hub, the linked lists are spokes:

```
add in a spoke      →  the hub, then every other spoke
tick in a spoke     →  the hub, then every other spoke
delete in a spoke   →  gone everywhere
anything in the hub →  every spoke
```

Items are matched **by name**, because the same item has a different uid in
every list. Two consequences worth knowing:

- A rename looks like a delete plus an add. Renames are picked up on the
  five-minute reconcile rather than instantly, since a to-do entity's state
  does not change when an item is only renamed.
- Two items with the same name on one list are treated as one.

The first sync adopts whatever the linked lists already contain and **leaves
the shop empty** — a shop is something you assign afterwards, in the card.

`homebasket_lists.sync_now` runs a pass immediately.

## HomeBasket products

When [HomeBasket](https://github.com/ivan1mihaylov/HomeBasket) is installed,
typing in the add field offers the products it knows, matched on name, brand or
category. Pick one and the item lands on the list already linked to it, with its
picture, category and details — no waiting for a name to match. Arrow keys walk
the list, Enter takes the highlighted one, and Enter with nothing highlighted
adds exactly what you typed.

An item typed out by hand, or arriving from a linked list, is linked to a
product only when the name matches one **exactly**. A near match would attach
the wrong nutrition to the wrong item, and the suggestions are there for
everything else.

HomeBasket can also put its scans straight onto one of these lists instead of
onto a to-do entity — the list is chosen in **HomeBasket's** settings.

### Scanning from the list

With HomeBasket installed, a barcode button appears next to the **+** in the add
row. It opens the phone's camera, and the product lands on this list — the right
kind of item, the shop guessed, counted if it is already there — without the
HomeBasket card being opened at all. A barcode nobody knows yet is left for
HomeBasket to name; the list says so and stays as it is. When the product
databases simply did not answer, the list says that instead: HomeBasket asks
again by itself (HomeBasket 0.12.0 or later), so scan it again later.

The product itself is remembered by HomeBasket, exactly as if it had been
scanned there: it joins the products it knows, and the scan shows in the
HomeBasket card's recent scans too.

The camera needs HTTPS. Chrome, Edge and the Android Companion app read
barcodes themselves; Safari and iOS cannot, so this integration ships a reader
and serves it from your own installation — nothing is fetched from a CDN, and
there is nothing to set up. `zxing_url` points the card at a build of your own
instead.

For a dark cupboard, a **light** button in the corner of the picture turns on
the phone's flashlight. It appears only when the camera says it has one it can
switch — Chrome and the Companion app on Android; Safari, and so every browser
on an iPhone, cannot.

### What you configure here is kept by HomeBasket

HomeBasket owns the products; this list should not be the only place that knows
one. So anything to buy that is added or configured here — its name, its
picture, the kind of shop it comes from — is handed to HomeBasket as a product
without a barcode, if HomeBasket is installed and **Recognise HomeBasket
products** is on.

From then on it is offered by name as you type, anywhere, with everything it
already knows. In the HomeBasket card you can give it a barcode by hand, after
which scanning that barcode finds this same product.

Renaming the line renames the product too, as changing its picture or its shop
category changes the product's. Only products a list made are kept up to date
this way: what Open Food Facts named is not a list's to rewrite, so renaming a
line of a scanned product changes only the line.

Tasks stay here: they are the list's own business, not products.

### Which shop each kind of thing is worth a reminder in

Items belong to a category of shop — groceries, bakery, greengrocer, butcher,
cosmetics, pharmacy, pet shop, building supplies. A product brings its own from
HomeBasket, which takes it from the database that knew the barcode; anything
typed by hand can be given one in its sheet.

Each category can name the zones it is worth a reminder in, in the list's
settings. A category that names none is reminded about everywhere, which is
what everything did before categories existed — so nothing changes until you
configure something.

On arrival, then:

- an item sent to a particular shop belongs to that shop and nowhere else;
- an item with no shop is reminded of at the zones its category names;
- an item whose category names no zones can be bought anywhere, as before.

### Something that is already on the list

Scanning the same product twice means two of it: the item's quantity goes up by
one rather than the line being repeated. That is the default, and it applies
wherever the item comes from — a scan, the card, an action or a voice
assistant. The list's **Something that is already on the list** setting changes
it to keeping the one that is there, or to writing a second line.

A task has no quantity to raise, so counting keeps the task that is already on
the list; only *add a second line* ever writes it twice.

Neither integration needs the other. Without HomeBasket, items simply carry no
product and there are no suggestions; without these lists, HomeBasket keeps
using its to-do entity.

## Photos

Every item can carry a photo of its own — a task, a loose vegetable, a part from
the hardware shop, or something HomeBasket already has a picture for. Open the
item and use the square at the top to take one with the phone's camera or pick
one from the gallery; it shows on the item's row from then on. Nothing is
written until **Save**, and the × on the picture removes it.

Tapping a picture on the list itself shows it over the whole screen; tapping it
again — or Escape — puts it away.

Photos are shrunk before they are sent, kept in Home Assistant's own storage
(`.storage/homebasket_lists_images/<list>/`) and read back over the
authenticated WebSocket API, so they are never served from a public path the
way files in `www/` are. Deleting an item deletes its photo, and so does
deleting the list.

An item linked to a HomeBasket product starts with that product's picture in the
square, marked as coming from HomeBasket — whether that is one a database
supplied or one somebody took. Tapping it takes your own, which then wins on the
row; the × only ever removes your own — the product's picture belongs to the
product, where every list can use it.

A photo put on something to buy goes to HomeBasket with the rest of what you
configure, so the same picture is there the next time that thing is added,
anywhere.

## Shops and reminders

A shop is a zone. Assign one to an item and it belongs to that shop; leave it
empty and the item can be bought anywhere.

### Being reminded at the shop

Turn **Remind me at the shop** on and the list does it by itself. When a
watched person reaches one of its shops and stays there for the configured
time, the phone that reported the arrival gets a notification with what is
still open for that shop — plus everything with no shop, since that can be
bought anywhere. Leaving before the time is up cancels it, so driving past a
shop says nothing, and each shop stays quiet for the cooldown afterwards.

The phone is found from the person's `source` tracker and its device, which is
the `notify.mobile_app_*` service of the app that reported the arrival. When
there is no such service the fallback setting is used, and when that is empty
too the reminder is left in the notifications panel.

Every reminder also fires `homebasket_lists_arrival`, with the list, the zone,
who arrived and what is open, so an automation can do something else with it.

### Doing it yourself

`homebasket_lists.get_items` with a `store` returns what to buy there —
**including the items with no shop**, since those can be bought anywhere:

```yaml
automation:
  - triggers:
      - trigger: zone
        entity_id: person.ivan
        zone: zone.kaufland
        event: enter
    actions:
      - action: homebasket_lists.get_items
        data:
          list: Shopping
          store: zone.kaufland
          status: needs_action
        response_variable: shopping
      - condition: template
        value_template: "{{ shopping.count > 0 }}"
      - action: notify.mobile_app_phone
        data:
          title: Kaufland
          message: >-
            {{ shopping['items'] | map(attribute='summary') | join(', ') }}
```

## The icon

The basket shown on the integrations page comes with the integration itself, in
`custom_components/homebasket_lists/brand/`. Home Assistant 2026.3 and later
serve it from there and prefer it over the central
[brands repository](https://github.com/home-assistant/brands), so there is
nothing to submit anywhere; older versions simply ignore the files.

## Voice

The lists are not to-do entities, so the built-in list phrases cannot reach
them. The integration registers intents of its own instead, and writes the
sentences for them into `custom_sentences/bg/` and `custom_sentences/en/`, which
is where Assist looks for phrases a custom integration adds.

| You say | What happens |
| --- | --- |
| *add milk to Shopping* | The item is added, and linked to a HomeBasket product when the name matches. |
| *I bought milk* | Ticked off on whichever list still has it, here and in every linked list. |
| *mark milk as done* | The same, said the other way. |
| *what is on Shopping* | Assist reads out what is left. |
| *what do I need to buy* | The products still open, grouped by the shop to buy them in, each with its quantity. |
| *what do I have to do* | The tasks still open, each with how long it takes. |
| *what are my tasks on Repairs* | The same, for one list. |

The last two answer for every list at once when no list is named, and say which
list each thing is on. They ask about kinds, so *what do I need to buy* returns
the products and *what do I have to do* the tasks — an item with no kind is
neither, and is only read out by *what is on &lt;list&gt;*.

Quantities are said rather than read out: an item written *eggs, 5 pcs* is
spoken as *eggs - 5 pieces*, and kg, g, l and ml are said in full too. Bulgarian
puts the count first, the way it is actually said — *5 броя яйца* — while
English leads with the name. A unit the answer's language does not know is said
exactly as it was typed.

Each line has several wordings: *what do I need to buy*, *what should I buy*,
*what is left to buy*, *what is on my shopping list* and *what do I need from
the shop* all ask the same thing, and so do *check off*, *tick off*, *complete*,
*I bought* and *I finished*. Bulgarian has the same spread. The full set is in
`intent.py`, and every one of the 800-odd wordings is checked against the
matcher Assist uses.

The list name can be left out when there is only one list. The files are
rewritten when a list is added or renamed, and are left alone when nothing
changed — so edits of your own survive until the names change. **Restart Home
Assistant, or reload Assist, after adding a list**, since sentences are read at
startup.

## Actions

| Action | What it does |
| --- | --- |
| `homebasket_lists.add_item` | Add an item with kind, shop, shop category, quantity, note or link. |
| `homebasket_lists.update_item` | Change an item. Only the fields you pass are touched. |
| `homebasket_lists.remove_item` | Delete it here and in every linked list. |
| `homebasket_lists.get_items` | Read items, filtered by shop, type or status. |
| `homebasket_lists.sync_now` | Run a sync pass now. |

Every action takes a `list` — the list's name. Leave it out when there is only
one list, or, where it makes sense, to act on all of them.

## Using it from another integration

```python
api = hass.data.get("homebasket_lists_api")
for board in api.lists:
    print(board["name"], len(board["items"]))

to_buy = api.items_for_store("zone.kaufland")

# Put something on a list, or add one more of it if it is already there.
result = await api.async_add_item("Milk", quantity=1, unit="pcs", department="groceries")
if result and result["increased"]:
    print(result["list"], "now has", result["item"]["quantity"])
```

`async_add_item` takes `entry_id` or `name` to say which list; with neither, the
only list there is. It returns None when that is not clear enough to act on, so
a caller can fall back to whatever it did before.

Since `api_version` 2 it also takes `photo`, a data URL of a JPEG, PNG or WebP
image, which becomes the item's own picture unless the item already has one:

```python
await api.async_add_item("Сьомга", photo="data:image/jpeg;base64,…")
```

Listen for `homebasket_lists_updated` to know when something changed.

## The card

```yaml
type: custom:homebasket-lists-card
```

| Option | Default | Description |
| --- | --- | --- |
| `title` | the list's name | Card heading. |
| `list` | all | One list, picked from those that exist. Empty shows a tab per list. |
| `language` | Home Assistant's | `bg` or `en`. Leave empty to follow Home Assistant. |
| `group_by_store` | `true` | Group open items under their shop. |
| `zxing_url` | `null` | A barcode reader of your own. One is shipped with the integration — see scanning, above. |
| `show_completed` | `true` | Show what is already ticked off. |

## Development

The parts that are hard to try by hand have tests that run without Home
Assistant:

```bash
python3 tests/test_sync.py      # the two-way sync
python3 tests/test_stores.py    # guessing a shop from Open Food Facts
python3 tests/test_arrivals.py  # shop reminders, shop categories, fixed kinds
python3 tests/test_sentences.py # the Assist phrases, parsed with hassil
python3 tests/test_voice.py     # what the assistant says back
python3 tests/test_photos.py    # the photos an item can carry
python3 tests/test_scan.py      # scanning, and what HomeBasket is told to keep
python3 tests/test_api_photo.py # a picture sent with an item by another integration
python3 tests/test_diagnostics.py # what a list's diagnostics give away, and what not
```

The scan, sentences and voice tests need `pip install voluptuous hassil`.

The sync test stands a fake to-do list up and walks an item through adding,
ticking and deleting from both sides; the arrivals test walks someone into a
shop, out of it again and back in; the sentences test expands every wording of
every phrase and checks each one comes back as the intent it was written for;
the photo test writes real files in a temporary folder.

**Validate** runs the HACS checks, hassfest and these tests on every push and
pull request.

The camera code — everything between `shared scanner: begin` and
`shared scanner: end` in the card — is the same, character for character, as in
HomeBasket Card. Validate compares the two and warns when they drift apart, so a
fix to scanning reaches both.

For an issue report, **Settings → Devices & services → HomeBasket Lists → the
list → ⋮ → Download diagnostics** gives the settings, what is on the list in
numbers, how the sync with each linked to-do list stands and whether HomeBasket
is there — without the items themselves, and without who is followed to the
shops.

## License

[MIT](LICENSE)
