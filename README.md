# LeapUnion | Official GitHub resources

[LeapUnion](https://leapunion.com/) helps brands create demand through [Video Commerce](https://leapunion.com/solutions/video-commerce/) and capture it through AI Commerce and [generative engine optimization (GEO)](https://leapunion.com/solutions/dtc-geo/).

## Does AI mention your brand or cite your website?

An answer can recommend a product using a retailer as its source. It can also cite your research without naming your brand. Track these signals separately.

### Run a local audit

Download [audit.py](audit.py) and [example.csv](example.csv) into the same folder. Run with Python 3.8 or later. No packages, API keys or uploads are required.

```sh
python3 audit.py example.csv
```

Expected output for the four synthetic answers

```text
mentioned: 2/4 (50.0%)
domain_cited: 2/4 (50.0%)
```

### Score your own answers

1. Choose a brand, its accepted spelling variants and its official domain. Record the prompts, dates, market, engine and search settings separately. Use a separate file for each comparison group.
2. Replace the demo rows with one row per valid answer. Use a unique answer_id. Exclude failed requests and report exclusions separately.
3. Set mentioned to 1 if the answer names the brand, otherwise 0. Set domain_cited to 1 if at least one cited URL belongs to the official domain or its subdomains, otherwise 0. Count repeated links in one answer only once.
4. Run the script again. Each rate uses all rows as its denominator. The script summarizes your labels and does not check duplicates or fetch answers. Keep private data local.

These rates describe the sampled answers. They do not measure traffic, sales or causal impact.

## LeapUnion research and product direction

- [How a shopper’s question led to bedding recommendations across ChatGPT and Google](https://leapunion.com/insights/customer-stories/bedding-ai-citation-case/)
- [Website citations for a home-climate brand](https://leapunion.com/insights/customer-stories/home-climate-geo-case/)

Our vision for **LEAP Orchestra** is to help teams decide which action to take across the customer journey. If AI answers omit an important product detail, a team could test clearer product documentation or a video demonstration, then repeat the same audit to look for a change.

[About LeapUnion](https://leapunion.com/about/) · [Contact LeapUnion](https://leapunion.com/contact/)
