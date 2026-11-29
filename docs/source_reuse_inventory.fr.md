# Business questions and source reuse rights inventory

Review dated 28 November 2026, with the request submission recorded on 29 November.
This register prepares the BMW deliverable scope and qualification of additional
sources. Statuses describe available evidence. They are neither permission nor a
legal opinion on rights applicable to sporting facts.

## Existing scope

`config/sources.json` contains 68 enabled reports from
imsa.results.alkamelcloud.com in JSON, CSV and PDF. They cover 34 races: Daytona
2022 and eleven races per season in 2023, 2024 and 2025. Schema qualification or
a passing test establishes technical behavior. Reuse permission needs separate evidence.

Silver pit-stop data already includes stop numbers, entry/exit times, drivers and
separate durations. Detailed Gold publication still needs its own grain,
definitions and acceptance criteria. Permission review also covers data already
integrated and derived results previously exposed.

## Consulted evidence

| Reference | Document and observed scope | Consequence for qualification |
| --- | --- | --- |
| A | [Al Kamel portal](https://imsa.alkamelsystems.com/), ownership and prior-consent notice for dissemination | Clarify redistribution with the competent rights holder. Application to the other host and derived analyses needs confirmation. |
| B | [IMSA Al Kamel archives](https://imsa.results.alkamelcloud.com/) | Public access and a report catalog are established. No open license was identified in the pages examined. |
| C | [NASCAR Digital Media Network terms](https://www.nascar.com/ndmnetworktermsofuse?mobileFooter=0&mobileHeader=0), effective 8 July 2025, linked from the IMSA footer | Review Intellectual Property Rights and Prohibited Use for each activity. The examined clause limits expressly permitted downloads to personal noncommercial use, subject to legal exceptions. Applicability to the CloudFront feed and archives needs confirmation. |
| D | [Public telemetry interface](https://d3aqeo5txo0gzi.cloudfront.net/) | Interface and consumer code are accessible. No real message was captured and no collection or reuse permission is established. |
| E | [AWS technical article](https://aws.amazon.com/jp/blogs/mobile/enduring-race-pace-how-imsa-delivers-real-time-gtp-telemetry-to-the-fans/) | Describes the GTP setup. It does not itself license the data. |
| F | [Official IMSA contact](https://www.imsa.com/contact-us) | Initial request sent to info@imsa.com on 28 November 2026 at 21:41; response pending. See the permissions register for its scope. |

## Candidate sources

For every row, automated collection, durable storage, transformation, public
display, raw redistribution and commercial use require separate qualification.
This register marks none of these activities as authorized.

| Family | Availability evidence | Data and questions | Remaining qualification |
| --- | --- | --- | --- |
| Existing classification and stops | 68 manifest reports, official provenance | Participations, classes, drivers, times, durations, BMW/class comparisons | Gather rights evidence, establish each report's status, detailed-stop Gold grain and preservation of Silver fields |
| Laps and sectors | [Official Sebring 2022 catalog](https://imsa.alkamelsystems.com/?evvent=05_Sebring+International+Raceway&season=22_2022), Time Cards, Analysis by Lap, Best Sector Times, CSV and Replay | Driver pace, sector deficits, stint trends | Open exact exports and schemas; identify invalid and pit laps; establish race-by-race coverage |
| Stints | [Daytona 2022 after 18 hours](https://imsa.results.alkamelcloud.com/Results/22_2022/02_Daytona%20International%20Speedway/01_IMSA%20WeatherTech%20SportsCar%20Championship/202201291340_Race/18_Hour%2018/20_Drive%20Time_Race_Unofficial.PDF), content examined | Driver, start/end laps and times, TRACK/PIT periods, cumulative driving time | Intermediate unofficial report; qualify final version and segmentation rules |
| Flags | [Daytona 2022 after 24 hours](https://imsa.results.alkamelcloud.com/Results/22_2022/02_Daytona%20International%20Speedway/01_IMSA%20WeatherTech%20SportsCar%20Championship/202201291340_Race/24_Hour%2024/25_FlagsAnalysis_Race.PDF), content examined | Clock times, elapsed times, durations, associated lap, stops under green or neutralization | Time alignment, midnight rollover, coverage and versions |
| Weather | [Daytona 2022 Practice 2](https://imsa.results.alkamelcloud.com/Results/22_2022/02_Daytona%20International%20Speedway/01_IMSA%20WeatherTech%20SportsCar%20Championship/202201271520_Practice%202/26_Weather_Practice%202.PDF), report examined | Air/track temperature, humidity, pressure, wind, association with pace | Verify numeric race series, frequency, units, time zone and coverage |
| Race-control messages | No usable source verified yet | Penalties, reasons, car and time | Find official document or feed; identify reversals/corrections and reuse conditions |
| Points and regulations | [IMSA regulations](https://www.imsa.com/competitors/2026-imsa-rules-regulations/) and points catalog | Race points, driving rules and stint compliance | Open exact season documents; distinguish race/championship/endurance rules; track amendments and penalties |
| Public telemetry | Interface D, public code examined | RPM, speed, gear, controls referenced by the code, energy, pit states, standings and session | Establish permission before collection; verify real connection/messages, schema, units, classes, timestamps, latency, duplicates and losses. Historical availability is not established. |
| Tires, fuel, setup, maintenance, costs | No adequate public source verified | Attributable degradation, failure risk, development return | Find an authorized source or partnership. Retain these questions without inventing measurements. |

## From source to deliverable

1. Identify producer, distributor, exact URLs and coverage.
2. Record explicit conditions and their dates for each of the six activities
   above. Retain written-permission references and restrictions.
3. When necessary, prepare a request covering collection at a defined frequency,
   private retention, derived analyses, public dashboard and possible
   redistribution. Clarify attribution, duration, revocation and commercial use.
   Sending a request requires the project owner's explicit instruction.
4. After clarification, qualify an authorized sample and inventory every field,
   unit, key, missing value and limitation.
5. Associate each field with a business question, check or provenance requirement.
   Explain why any data remains unusable.
6. Define Silver and Gold contracts, write tests, validate joins and publish only
   within the authorized scope.

## Decision status

Official provenance is established for several families. No additional source has
a complete reuse-permission record in this inventory. Public source access and
a third-party library do not establish rights. The project's code license does
not transfer data producers' rights.

The historical `source_inventory.fr.md` remains a technical observation dated
6 November. This register does not certify exhaustive coverage by race and field.
Next steps are to gather any existing permissions and clarify uses with competent
rights holders. Synthetic tests and local-column inventories allow design work
to continue during that clarification.
