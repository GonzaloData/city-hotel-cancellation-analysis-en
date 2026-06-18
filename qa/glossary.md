# Translation contract — glossary, formatting & do-not-translate

> Shared source of truth for every translation agent. The goal: **professional,
> recruiter-facing data-analyst English** that preserves meaning, structure and
> every figure. Translate **sense, not words**. US English spelling
> (analyze, behavior, color, modeling).

---

## 1. Number & date formatting (Spanish → English)

This is the single highest-risk area. **Change the format, never the value.**

| Spanish | English | Note |
|---|---|---|
| `30,07 %` | `30.07%` | comma→point decimal; **no space** before `%` |
| `53.050` / `119.390` / `86.999` | `53,050` / `119,390` / `86,999` | point→comma thousands |
| `1,9×` / `3,1×` | `1.9×` / `3.1×` | decimal point; keep `×` |
| `198,5 d` | `198.5 days` (or `198.5 d`) | decimal point |
| `±0,1pp` | `±0.1pp` | percentage points |
| `julio 2015 – agosto 2017` | `July 2015 – August 2017` | keep en dash `–` |
| `jul 2015 – ago 2017` | `Jul 2015 – Aug 2017` | abbreviated months |
| `oct 2014 – sep 2017` | `Oct 2014 – Sep 2017` | |
| `p. ej.` / `ej:` | `e.g.` | |
| `≈`, `±`, `→`, `·`, `€` | keep as-is | |

Spanish month names in **prose** translate (`abril` → April). Month names that are
**data values** (`arrival_date_month` = January…December) are already English — keep.

---

## 2. Do NOT translate (literal data values, identifiers, proper nouns)

**Data values (verbatim — they are categories in the CSV):**
- Hotel names: `City Hotel`, `Resort Hotel` (proper nouns — keep capitalized).
- `market_segment`: Online TA · Offline TA/TO · Groups · Direct · Corporate · Complementary · Aviation · Undefined
- `distribution_channel`: Direct · Corporate · TA/TO · GDS · Undefined
- `deposit_type`: No Deposit · Non Refund · Refundable
- `customer_type`: Transient · Transient-Party · Contract · Group
- `meal`: BB · HB · FB · SC · Undefined
- `reservation_status`: Check-Out · Canceled · No-Show
- room types: A–H, I, K, L, P

**Code & schema (verbatim):** all column names (`is_canceled`, `lead_time`,
`arrival_date_month`, `market_segment`, `deposit_type`, `adr`,
`total_of_special_requests`, `previous_cancellations`, `is_repeated_guest`,
`reservation_status`, `reservation_status_date`, …); variable/view names
(`df_clean`, `bookings`, `city`); functions (`NTILE`, `value_counts()`, `.style`,
`isnull()`, `dropna`); libraries/tools (DuckDB, pandas, Jupyter, Tableau, Python,
SQL, jinja2).

**Keep as-is:** URLs, the DOI, author names (Antonio, de Almeida & Nunes), Kaggle,
"Google Data Analytics", "capstone", "case study", CC BY 4.0, MIT, ROCCC, ADR,
overbooking, lead time, repeat guest, data leakage, profiling, outliers, stakeholders.

**Translate proper place name:** `Lisboa` → **Lisbon**. Keep `Algarve`, `Portugal`.
Descriptor `hotel urbano` → **urban hotel** (lowercase — do NOT write "City Hotel"
for the descriptor, to avoid colliding with the proper name).

---

## 3. Domain glossary (ES → EN)

| Spanish | English |
|---|---|
| reserva | booking *(noun; but keep the column `reservation_status`)* |
| tasa de cancelación | cancellation rate |
| factores de cancelación | cancellation drivers / cancellation factors |
| antelación | lead time; *"con >90 días de antelación"* → "booked more than 90 days ahead" |
| tipo de depósito | deposit type |
| peticiones especiales | special requests |
| señales de cliente | customer signals |
| canal de venta / de distribución | sales channel / distribution channel |
| segmento (de mercado) | (market) segment |
| cancelaciones previas | previous cancellations |
| cliente repetido / repeat guest | repeat guest |
| previsión de ocupación | occupancy forecasting |
| planificación de personal | staffing / staff planning |
| ingresos | revenue |
| habitación que se revende tarde o queda vacía | a room resold late or left empty |
| perfil de máximo riesgo | highest-risk profile |
| el giro | the twist |
| la revelación | the reveal / what it reveals |
| el dato que engañaba / parecía la respuesta | the figure that misled / looked like the answer |
| selección, no causa(lidad) | selection, not causation |
| asociación ≠ causalidad | association ≠ causation |
| sesgo de selección | selection bias |
| nulos / valores faltantes | nulls / missing values |
| nulos disfrazados | disguised nulls |
| valores imposibles / sospechosos | impossible / suspicious values |
| duplicados exactos | exact duplicates |
| imputar | impute |
| variable objetivo | target variable |
| tramo (de lead time) | band (lead-time band) |
| media / mediana / desviación estándar | mean / median / standard deviation |
| monotónico/a | monotonic |
| umbral | threshold |
| accionable | actionable |
| recomendaciones | recommendations |
| confirmación escalonada | staggered confirmation *(reminders at 60 and 30 days before the stay)* |
| engagement pre-llegada | pre-arrival engagement |
| check-in online | online check-in |
| garantía diferenciada por riesgo | risk-based guarantee |
| no un Non Refund universal | not a blanket Non Refund policy |
| alcance / fuera de alcance | scope / out of scope |
| hallazgos clave | key findings |
| arco narrativo | narrative arc |
| titular | headline |
| portada | title slide |
| clímax | climax |
| próximos pasos | next steps |
| base de referencia | baseline |
| regla de los 5 segundos | the 5-second rule |
| apta para daltonismo | colorblind-safe |
| color de acento | accent color |
| mapa de calor | heatmap |
| barras horizontales / verticales | horizontal / vertical bars |
| evaluación ROCCC | ROCCC assessment |
| diccionario de datos | data dictionary |
| registro de cambios | changelog |
| versión modificada | modified version |
| atribución | attribution |
| régimen de comida | meal plan |
| noches entre semana / fin de semana | weeknights / weekend nights |
| tarifa media diaria | Average Daily Rate (ADR) |
| Dirección (stakeholder) | Management |
| Recepción / Operaciones | Front Desk / Operations |
| Fase N | Phase N *(Ask · Prepare · Process · Analyze · Share · Act)* |

---

## 4. SQL alias map (notebook 03 + `04_analyze.sql` must match exactly)

Aliases are translated; **logic is untouched**. Agents C (notebooks) and D (SQL)
use this identical map so re-running the notebooks reproduces the figures.

| Spanish alias | English alias |
|---|---|
| `media` | `mean` |
| `mediana` | `median` |
| `minimo` / `maximo` | `minimum` / `maximum` |
| `desv_std` | `stddev` |
| `canceladas` | `cancellations` |
| `reservas` | `bookings` |
| `tramo_lead_time` | `lead_time_band` |
| `grupo` | `group_label` |
| `lead_time_medio` / `lead_time_mediana` | `lead_time_mean` / `lead_time_median` |
| `peticiones` | `special_requests` |
| `pct_del_volumen` | `pct_of_volume` |
| `pct_de_cancelaciones` | `pct_of_cancellations` |
| `pct_del_total_cancelaciones` | `pct_of_all_cancellations` |
| `cancelaciones_previas` | `prev_cancellations_band` *(NOT `previous_cancellations` — that would shadow the real column in GROUP BY)* |
| `canceladas_total` / `reservas_total` | `cancellations_total` / `bookings_total` |
| CASE label `Resto` | `Rest` |
| `variable`, `cancel_rate_pct`, `adr_quartile`, `total_bookings`, `total_city` | keep (already English) |

> `group` is reserved in SQL → use `group_label` (aliased with `AS group_label`).

---

## 5. File rename map (update ALL cross-references)

| Spanish | English |
|---|---|
| `docs/auditoria_portafolio.md` | `docs/portfolio_audit.md` |
| `presentation/guion_presentacion.md` | `presentation/presentation_script.md` |
| `presentation/City_Hotel_cancelaciones.pptx` | `presentation/City_Hotel_cancellations.pptx` |
| `presentation/charts/antelacion_x_deposito.png` | `presentation/charts/lead_time_by_deposit.png` |
| `presentation/charts/deposito.png` | `presentation/charts/deposit.png` |
| `presentation/charts/lead_time.png` | `presentation/charts/lead_time.png` *(unchanged)* |
| `presentation/charts/matriz_riesgo.png` | `presentation/charts/risk_matrix.png` |
| `presentation/charts/peticiones.png` | `presentation/charts/special_requests.png` |
| `presentation/charts/segmento.png` | `presentation/charts/segment.png` |
| `tableau_plan.md`, `business_task.md`, `data_dictionary.md`, `changelog.md`, READMEs | keep names |

Any link or path mentioning a renamed file (README tree, internal links, notebook
text) must be updated to the English name.

---

## 6. Style notes

- Preserve all markdown structure: headings, tables, blockquotes, code fences,
  emojis (📊 etc.), inline backticks around identifiers, internal links.
- Slide headlines stay punchy and lead with the insight (e.g. "Online TA cancels
  36% — and drives 79% of all cancellations").
- Keep the rigor language intact: association vs. causation, selection bias,
  data-leakage control, baseline always visible.
- Don't add facts, hedges, or numbers that aren't in the source. If a figure
  appears, it must match `number_registry.md`.
