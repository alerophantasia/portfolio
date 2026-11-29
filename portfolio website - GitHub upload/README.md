# Alex Rosa Fantasia Photography

A responsive portfolio and installable web app for Italian-born, U.S.-based photographer Alex Rosa Fantasia. Includes a curated photographic series, Pixieset print-store links, and service booking requests.

## Run locally

Requires Python 3.9 or newer. From this folder, run:

```sh
python3 server.py
```

Then open http://localhost:4173. Keep the terminal running while you use the site. For a phone preview on the same Wi-Fi, start it with `HOST=0.0.0.0 python3 server.py`, then open `http://YOUR-COMPUTER-IP:4173` on your phone. The site can be installed from the mobile browser's Share/Add to Home Screen menu. The local app shell and selected photos are cached for offline viewing. For public access and PWA installs, deploy behind HTTPS on a host that supports Python.

## Add photographs

The curated series uses edited photos from `photos/New photographs/`. To feature another image, add it to the gallery grid in `index.html`, give it descriptive alt text, and use a concise title for its image type. Avoid reusing a photo already displayed elsewhere on the site. The full photo archive is not displayed on the public page.

Photos are public assets: visitors can use their browser's normal image actions, request the image URLs, or take screenshots. Keep full-resolution originals private and use smaller, optionally watermarked copies for public pages.

## Enable print payments and booking requests

### Prints with Pixieset

The print section's “Request a print” and “Browse the collection” links open `https://phantasia.pixieset.com/`. Pixieset handles the available images, sizes, current prices, checkout, and print fulfillment. Update the default `PIXIESET_STORE_URL` in `.env.example` or set it in `.env` if you change stores. Configure print products, shipping, taxes, and lab fulfillment in Pixieset before publishing.

### Services and booking

The Services section lists photography and website-development starting prices for the DMV, plus the sliding-scale and additional-cost notes. Update these prices and descriptions in `index.html` when your offers change. Required inquiry fields are marked with an asterisk; “A few details” is optional. The form requires an email address, phone number, preferred contact method (email, phone, or text), name, service, and preferred project/session date. It reports the specific missing or invalid required field. The date field links to the Google booking calendar, but the visitor must enter the date manually. The form always opens the visitor's email app with the inquiry addressed to `CONTACT_EMAIL`; the visitor must review and send the draft themselves. Set `CONTACT_EMAIL` in `.env` to change the recipient; it defaults to Alex's contact address.

The Google Calendar appointment link is in `index.html`. Google does not allow this booking page to be embedded in an iframe, so the site opens it in a new tab. Requests and calendar selections are not service confirmations; the written policy on the page explains deposits, balances, rescheduling, refunds, and confirmation. Update the policy in `index.html` if your terms change. Set your social link in `INSTAGRAM_URL`.

## Desktop and mobile

The responsive site works in desktop and mobile browsers, and can be installed as a Progressive Web App from a mobile browser. It includes a small offline app shell. A native iOS/Android app distributed through app stores would be a separate project.

The age shown in the About section updates automatically each March 26.

## Accessibility

The interface uses a light warm-white canvas, deep blue-green text, soft sage panels, and restrained orange accents. Links, required fields, and errors also use non-color cues. Inter is used for body and interface text, with Playfair Display reserved for large editorial headings. The site supports keyboard navigation with a skip link and visible focus indicators, announces navigation state and form errors, provides image alternatives, uses touch-friendly controls, and respects reduced-motion preferences. Test the live site with keyboard-only navigation and assistive technology before publishing changes.
