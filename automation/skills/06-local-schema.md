# 6. Local schema markup
Every page references the Pharmacy entity on the home page (id .../#pharmacy) and carries BreadcrumbList and og:image. FAQ pages carry FAQPage and speakable.
Never add Review or AggregateRating markup. The daily audit checks JSON-LD parses, Breadcrumb exists, and no review schema appears.
Home page Pharmacy node must keep the fixed NAP, coordinates, 24-hour opening hours, license number and areaServed for the confirmed areas only.
