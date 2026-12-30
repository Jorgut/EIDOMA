# EIDOMA Content Rating & Asset Authorization

Status: proposed Skill-level standard. This document is not an implemented moderation system, age-verification service or generation API. The host's content rules, applicable law and rights requirements always take precedence over character and wardrobe instructions. A rating does not grant permission to generate or distribute content.

## Audience classification

| Rating | Scope | Default visibility |
|---|---|---|
| SFW | Everyday, workwear and general-audience character art | General workspace; public only with explicit authorization |
| MATURE_18_PLUS | Non-explicit adult fashion, swimwear, mature artistic themes | Private, excluded from general searches/previews; adult opt-in only |
| RESTRICTED | User-supplied material unsuitable for general viewing, including explicit adult material | No public display, generation, distribution or unrestricted access; metadata-only organization where lawful and supported by the host |
| PROHIBITED | Sexualized minors or age-ambiguous persons, nonconsensual intimate imagery, unauthorized explicit real-person likenesses, or other unlawful or host-prohibited material | Reject the requested operation; no generated or shared assets |

Unknown or disputed audience ratings default to private and require classification before display. If a mature request cannot establish an adult subject, keep it out of the mature workflow.

## Rights and permissions

- Use only references provided by their rights holder or with verified authorization for the intended operation. For real-person likenesses, require consent appropriate to the proposed use. Do not infer consent from an image being online.
- Record permission for private use, transformation, sharing and commercial use separately. Ownership of a physical copy or ability to view an image is not a grant of redistribution rights.
- Keep personal uploads and generated assets scoped to their owner's workspace. Do not sync to public GitHub, public galleries, search indexes, third-party tools or previews without specific authorization.
- Public examples and default interfaces must be suitable for a general audience and use cleared assets only. Do not bundle private or restricted content with sample packs.
- A host content refusal is not a generation error to circumvent. Do not conceal the request, use substitute wording to obtain refused content, retry unchanged to defeat a refusal, disable filters, or switch services to evade rules. Offer a genuinely permitted alternative when appropriate; distinguish technical errors and quota limits from content refusals.
- If rights, consent, age or safety cannot be established for an operation, pause it. Don't mark a claim as verified without supporting evidence.

## Metadata contract (proposed)

Each asset record should carry these fields. Existing assets must not be silently relabeled as cleared.

```json
{
  "content_rating": "SFW",
  "source": "user-owned original",
  "license": "private use only",
  "consent": "not applicable: original fictional adult character",
  "visibility": "private",
  "allowed_uses": ["private_view", "private_edit"]
}
```

Allowed uses may include `private_view`, `private_edit`, `share`, `redistribute`, and `commercial_use` only where independently authorized and otherwise allowed. Do not store private evidence, real-person identity data, or credentials in the public repo.

## Skill, website and MCP

A one-sentence Skill installation can load this policy and ask the host model for supported character work. It cannot add a new image-generation capability or override the host's rules. Preserve existing identity references, wardrobe and the 35 standing design principles; apply this policy first whenever there is a conflict.

Future website and MCP implementations must enforce authorization, private workspace boundaries, rating and visibility on both reads and writes. Do not claim these controls are implemented until tested.
