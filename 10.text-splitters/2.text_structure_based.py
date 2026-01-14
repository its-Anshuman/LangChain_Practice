from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
Space exploration has led to incredible scientific discoveries. From landing on the Moon to exploring Mars, humanity continues to push the boundaries of what’s possible beyond our planet.

These missions have not only expanded our knowledge of the universe but have also contributed to advancements in technology here on Earth. Satellite communications, GPS, and even certain medical imaging techniques trace their roots back to innovations driven by space programs.

Over the decades, NASA, ESA, ISRO, and private companies like SpaceX and Blue Origin have accelerated the pace of space missions. Each launch carries with it not only scientific instruments but the hopes of millions who dream of interplanetary travel.

The International Space Station stands as a testament to international cooperation. Astronauts from various countries live and work together, conducting experiments that benefit life both in space and on Earth. The ISS has revealed insights into the effects of microgravity on the human body, plant growth, and even materials science.

Future missions aim to establish permanent bases on the Moon and eventually send humans to Mars. These endeavors require advancements in propulsion systems, life-support technologies, radiation protection, and sustainable habitat construction.

Space telescopes like Hubble and James Webb have allowed scientists to peer deeper into the cosmos than ever before. They provide images of distant galaxies, exoplanets, and cosmic phenomena that help us understand the origins and evolution of the universe.

As private spaceflight becomes more common, discussions about space tourism, asteroid mining, and planetary protection grow increasingly important. Ensuring space remains sustainable and accessible for future generations is a responsibility shared by all spacefaring nations and organizations.

Ultimately, space exploration is not just about discovering the unknown—it is a reflection of humanity’s curiosity, ambition, and desire to expand our understanding of the cosmos.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=0,
)

chunks = splitter.split_text(text)

print(len(chunks))
print(chunks)
